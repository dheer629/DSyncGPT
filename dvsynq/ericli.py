"""Launch the installed interactive client in its own Windows console."""
import os
from pathlib import Path, PureWindowsPath
import subprocess


def local_launcher(value):
    p = PureWindowsPath(value)
    return (p.is_absolute() and len(p.drive) == 2
            and p.suffix.lower() in {".exe", ".cmd", ".bat"}
            and ".." not in p.parts
            and not any(ord(c) < 32 or c in '"%&|<>^!:' for c in value[2:]))


def detect():
    if os.name != "nt":
        return {"errorMessage": "Ericli requires DVSynq running on Windows."}
    override = os.environ.get("DVSYNQ_ERICLI_PATH")
    if override:
        candidates = [override]
    else:
        candidates = (str(Path(folder.strip('"')) / ("ericli" + ext))
                      for folder in os.get_exec_path() if folder
                      for ext in (".exe", ".cmd", ".bat"))
    for candidate in candidates:
        if local_launcher(candidate) and Path(candidate).is_file():
            return {"path": candidate}
    return {"errorMessage": ("Check DVSYNQ_ERICLI_PATH." if override else "Ericli was not found on PATH.")
            + " Run where.exe ericli in CMD. Set DVSYNQ_ERICLI_PATH to the full local path of a trusted .exe, .cmd or .bat file without arguments, then restart DVSynq."}


def command(path):
    if not local_launcher(path):
        raise ValueError("Invalid Ericli launcher")
    cmd = Path(os.environ["SystemRoot"]) / "System32" / "cmd.exe"
    # Start with echo so CMD preserves the quotes around paths containing spaces.
    return f'"{cmd}" /D /V:OFF /K echo "{path}" & "{path}"'


def launch(request):
    path = detect().get("path")
    if not path or request != {"approve": True, "path": path}:
        raise ValueError("Reopen Ericli and approve the detected launcher.")
    subprocess.Popen(command(path), cwd=Path.home(), creationflags=subprocess.CREATE_NEW_CONSOLE)
    return {"launched": True}
