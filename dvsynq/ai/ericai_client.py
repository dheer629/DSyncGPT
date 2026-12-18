"""Optional EricAI support through the user's separately installed Python SDK."""
from __future__ import annotations

import asyncio
import json
import os
from pathlib import Path
import subprocess
import sys

from .llm import LLMClient, LLMError

# Fixed program, no shell interpolation. Only request JSON crosses stdin.
# Reserve the original stdout pipe for a single reply. SDK SSO output (including
# any native writes to fd 1) must not be forwarded to a log or the webview.
BRIDGE = r'''
import json, os, sys
reply = os.fdopen(os.dup(1), "wb")
os.dup2(2, 1)

def run(req):
    from ericai import EricAI
    client = EricAI()
    if req["op"] == "models":
        page = client.models.list()
        items = page.get("data", []) if isinstance(page, dict) else getattr(page, "data", page)
        ids = []
        for item in items:
            name = item.get("id") if isinstance(item, dict) else getattr(item, "id", item)
            if isinstance(name, str) and name.strip():
                ids.append(name.strip())
        return {"models": list(dict.fromkeys(ids))}
    result = client.chat.completions.create(**req["body"])
    if isinstance(result, dict):
        data = result
    elif hasattr(result, "model_dump"):
        data = result.model_dump()
    elif hasattr(result, "dict"):
        data = result.dict()
    else:
        data = {"choices": [{"message": {"content": result.choices[0].message.content}}]}
    return {"choices": data["choices"], "usage": data.get("usage") or {}}

try:
    result = run(json.loads(sys.stdin.buffer.read()))
    encoded = json.dumps(result).encode()
except ModuleNotFoundError as exc:
    encoded = json.dumps({"error": "missing" if exc.name == "ericai" else "dependency"}).encode()
except (Exception, SystemExit) as exc:
    status = getattr(exc, "status_code", None)
    encoded = json.dumps({"error": str(status) if status in (400, 401, 403, 404, 429) else "failed"}).encode()
reply.write(encoded)
reply.close()
'''

MISSING = ("EricAI SDK not found. Set DVSYNQ_ERICAI_PYTHON to the full path of the Python "
           "interpreter containing the approved EricAI client, then restart DVSynq.")
ERRORS = {
    "missing": MISSING,
    "dependency": "An EricAI dependency is missing. Check the SDK's Python environment.",
    "400": "EricAI rejected the request. Check the model and its support for tools or attachments.",
    "401": "EricAI authentication failed. Renew your SDK sign-in or check ERICAI_API_KEY.",
    "403": "EricAI denied access. Check project and model permissions.",
    "404": "EricAI model unavailable. Choose an accessible model with Browse.",
    "429": "EricAI rate limit reached. Try again later.",
}
FAILED = "EricAI request failed. Check the SDK installation, corporate network and sign-in."


def interpreter() -> str:
    # The executable cannot be supplied by a web request, AI tool or imported configuration.
    explicit = os.getenv("DVSYNQ_ERICAI_PYTHON", "").strip().strip('"')
    if explicit:
        path = Path(explicit)
        if not path.is_absolute() or not path.is_file():
            raise LLMError(MISSING)
        return str(path)
    paths = []
    if os.getenv("VIRTUAL_ENV"):
        paths.append(Path(os.environ["VIRTUAL_ENV"]) / ("Scripts" if os.name == "nt" else "bin"))
    paths += [Path(p.strip('"')) for p in os.get_exec_path() if p]
    dirs = [p for p in paths if p.is_absolute() and p != Path.cwd()]
    names = ["python.exe"] if os.name == "nt" else ["python3", "python"]
    for folder in dirs:
        if (folder / ("ericai.exe" if os.name == "nt" else "ericai")).is_file():
            for parent in (folder, folder.parent):
                for name in names:
                    if (parent / name).is_file():
                        return str(parent / name)
    if not getattr(sys, "frozen", False):
        return sys.executable
    raise LLMError(MISSING)


class EricAIClient(LLMClient):
    def __init__(self, model, timeout=300, tools=False):
        super().__init__("ericai", "", None, model, timeout=timeout)
        self.allow_tools = tools

    async def _run(self, request):
        env = {k: v for k, v in os.environ.items() if k.upper().startswith("ERICAI_") or k.upper() in {
            "PATH", "PATHEXT", "SYSTEMROOT", "SYSTEMDRIVE", "WINDIR", "APPDATA", "LOCALAPPDATA",
            "HOME", "USERPROFILE", "HOMEDRIVE", "HOMEPATH", "USERNAME", "USER", "TEMP", "TMP",
            "HTTPS_PROXY", "HTTP_PROXY", "NO_PROXY", "ALL_PROXY", "SSL_CERT_FILE", "SSL_CERT_DIR",
            "REQUESTS_CA_BUNDLE", "BROWSER", "DISPLAY", "WAYLAND_DISPLAY", "XDG_RUNTIME_DIR",
            "XDG_CONFIG_HOME", "XDG_CACHE_HOME", "DBUS_SESSION_BUS_ADDRESS", "LANG", "COMSPEC",
        }}
        try:
            proc = await asyncio.create_subprocess_exec(
                interpreter(), "-I", "-X", "utf8", "-c", BRIDGE, env=env, cwd=str(Path.home()),
                stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.DEVNULL,
                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        except OSError:
            raise LLMError(MISSING) from None
        try:
            data, _ = await asyncio.wait_for(proc.communicate(json.dumps(request).encode()), self.timeout or 300)
        except asyncio.TimeoutError:
            raise LLMError("EricAI timed out. Complete the SDK sign-in and retry.") from None
        finally:
            if proc.returncode is None:
                try:
                    proc.kill()
                except ProcessLookupError:
                    pass
                await proc.wait()
        try:
            result = json.loads(data)
        except (ValueError, UnicodeError):
            raise LLMError(FAILED) from None
        if proc.returncode or not isinstance(result, dict) or result.get("error"):
            raise LLMError(ERRORS.get(result.get("error"), FAILED) if isinstance(result, dict) else FAILED)
        return result

    async def list_models(self):
        ids = (await self._run({"op": "models"}))["models"]
        if not ids:
            raise LLMError("EricAI returned no models. Check access or enter an authorized model ID manually.")
        return [dict(id=name, name=name, tools=False) for name in ids]

    async def chat(self, messages, tools=None, max_tokens=None, on_delta=None, stop=None):
        body = {"model": self.model, "messages": messages}
        if self.allow_tools and tools:
            body["tools"] = [{"type": "function", "function": spec} for spec in tools]
        result = await self._run({"op": "chat", "body": body})
        if not result.get("choices"):
            raise LLMError("EricAI returned no completion.")
        parsed = self._parse_oa(result)
        if parsed["tool_calls"] and not body.get("tools"):
            raise LLMError("EricAI returned unexpected tool calls. No commands were sent.")
        return parsed
