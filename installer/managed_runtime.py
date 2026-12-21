"""Embedded by PyInstaller in managed distributions, including the direct CLI entry."""
import ctypes
import os
import sys
from pathlib import Path


def known_folder(folder):
    buffer = ctypes.create_unicode_buffer(260)
    if ctypes.windll.shell32.SHGetFolderPathW(None, folder, None, 0, buffer) != 0 or not Path(buffer.value).is_absolute():
        raise RuntimeError("Windows profile directories unavailable. Managed launch stopped.")
    return Path(buffer.value)


sys.dvsynq_machine_policy = known_folder(0x23) / "DVSynq" / "site-policy.json"
os.environ["DVSYNQ_HOME"] = str(known_folder(0x1C) / "DVSynq-Managed")
