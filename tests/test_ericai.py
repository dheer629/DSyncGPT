"""Exercise a separate Python environment without corporate accounts or network calls."""
import asyncio
import json
import os
import sys
from types import SimpleNamespace
import venv

import pytest

from dvsynq.ai.agent import Agent
from dvsynq.ai.ericai_client import EricAIClient
from dvsynq.ai.llm import LLMError
from dvsynq.config import Store


SDK = '''
import os
from types import SimpleNamespace
print("SDK diagnostic should not escape")
assert not os.getenv("OPENAI_API_KEY")

class EricAI:
    def __init__(self):
        self.models = self
        self.chat = self
        self.completions = self

    def list(self):
        return SimpleNamespace(data=[SimpleNamespace(id="mistralai/Mistral-Nemo-Instruct-2407"),
                                     {"id": "demo-chat"}])

    def create(self, model, messages, tools=None):
        if model == "denied":
            exc = RuntimeError("sensitive " + os.environ.get("ERICAI_API_KEY", ""))
            exc.status_code = 403
            raise exc
        if model == "wait":
            import time
            time.sleep(20)
        msg = {"content": "Demo answer" if messages[-1]["content"] != "Reply with exactly: DVSynq OK" else "DVSynq OK"}
        if tools or model == "unexpected":
            msg["tool_calls"] = [{"id":"demo", "function":{"name":"run_command","arguments":'{"command":"pwd"}'}}]
        return {"choices": [{"message":msg}]}
'''


def fixture_python(root):
    venv.EnvBuilder(with_pip=False).create(root)
    folder = root / ("Lib" if os.name == "nt" else "lib/python%d.%d" % sys.version_info[:2]) / "site-packages"
    (folder / "ericai.py").write_text(SDK, encoding="utf-8")
    return root / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def test_ericai_sdk(tmp_path, monkeypatch):
    exe = fixture_python(tmp_path / "SDK test")
    monkeypatch.setenv("DVSYNQ_ERICAI_PYTHON", str(exe))
    monkeypatch.setenv("OPENAI_API_KEY", "unrelated")
    monkeypatch.delenv("ERICAI_API_KEY", raising=False)
    st = Store(tmp_path / "demo")
    agent = Agent.__new__(Agent)
    agent.app = SimpleNamespace(store=st)
    draft = agent.client({"provider": "ericai"})
    assert st.settings["ai"]["provider"] == "openrouter"
    assert draft.model == "auto" and not draft.api_key
    picked = asyncio.run(agent.choose_model(draft, "auto"))
    assert picked == "mistralai/Mistral-Nemo-Instruct-2407"
    st.update_settings({"ai": {"provider": "ericai", "model": picked}})
    msgs = [{"role": "user", "content": "Hello"}]
    tools = [{"name": "run_command", "parameters": {}, "description": "test"}]
    result = asyncio.run(agent.client().chat(msgs, tools))
    assert result["content"] == "Demo answer" and not result["tool_calls"]
    with pytest.raises(LLMError, match="unexpected tool"):
        asyncio.run(EricAIClient("unexpected").chat(msgs))
    st.update_settings({"ai": {"ericai_tools": True}})
    result = asyncio.run(agent.client().chat(msgs, tools))
    assert result["tool_calls"] == [{"id": "demo", "name": "run_command", "arguments": {"command": "pwd"}}]
    monkeypatch.setenv("ERICAI_API_KEY", "private-test-value")
    with pytest.raises(LLMError, match="denied access") as err:
        asyncio.run(EricAIClient("denied").chat(msgs))
    assert "private-test-value" not in str(err.value) + json.dumps(st.public_settings())
    with pytest.raises(LLMError, match="timed out"):
        asyncio.run(EricAIClient("wait", timeout=.1).chat(msgs))


def test_missing_sdk(tmp_path, monkeypatch):
    monkeypatch.setenv("DVSYNQ_ERICAI_PYTHON", str(tmp_path / "missing"))
    with pytest.raises(LLMError, match="DVSYNQ_ERICAI_PYTHON"):
        asyncio.run(EricAIClient("auto").list_models())
