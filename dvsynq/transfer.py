"""DVSynq Transfer - WinSCP-style local <-> remote file transfer.

The engine runs on the user's PC (DVSynq is local-first), so "local" is the real Windows filesystem: browse drives and
folders, and copy files or whole folders (recursively) to/from the SSH host over SFTP, or SCP when the server has no SFTP
subsystem. Progress is reported per file; nothing is overwritten unless the caller says so."""
from __future__ import annotations

import os
import hashlib
import secrets
import posixpath
import shutil
import stat as st
import sys
import time
from pathlib import Path

from . import scp as scpmod

IS_WINDOWS = sys.platform.startswith("win")


# ====================================================================== local filesystem
def places() -> dict:
    home = Path.home()
    out = {"Home": str(home)}
    for name in ("Desktop", "Downloads", "Documents"):
        cand = [home / name, home / "OneDrive" / name]
        for c in cand:
            if c.is_dir():
                out[name] = str(c)
                break
    return out


def drives() -> list[str]:
    if IS_WINDOWS:
        import string
        return [f"{d}:\\" for d in string.ascii_uppercase if os.path.exists(f"{d}:\\")]
    return ["/"]


def list_local(path: str = "") -> dict:
    p = Path(os.path.expandvars(os.path.expanduser(path))) if path else Path.home()
    if IS_WINDOWS and path in ("\\", "/", "drives"):
        return {"path": "", "parent": "", "drives": drives(), "entries": [{"name": d, "dir": True, "size": 0, "mtime": 0, "drive": True} for d in drives()],
                "places": places()}
    p = p.resolve()
    if not p.is_dir():
        raise ValueError(f"not a folder: {p}")
    ents = []
    with os.scandir(p) as it:
        for e in it:
            try:
                s = e.stat(follow_symlinks=True)
                ents.append({"name": e.name, "dir": e.is_dir(), "size": 0 if e.is_dir() else s.st_size, "mtime": s.st_mtime,
                             "hidden": e.name.startswith(".")})
            except OSError:
                continue
    ents.sort(key=lambda x: (not x["dir"], x["name"].lower()))
    parent = str(p.parent) if p.parent != p else ("drives" if IS_WINDOWS else "")
    return {"path": str(p), "parent": parent, "entries": ents, "places": places(), "drives": drives(), "sep": os.sep}


def local_op(action: str, path: str, new_name: str = "") -> dict:
    p = Path(path)
    if action == "mkdir":
        p.mkdir(parents=False, exist_ok=False)
    elif action == "rename":
        if not new_name or "/" in new_name or "\\" in new_name:
            raise ValueError("new name must be a plain file name")
        q = p.with_name(new_name)
        if q.exists():
            raise FileExistsError(f"'{q.name}' already exists")
        p.rename(q)
    elif action == "delete":
        if p.is_dir() and not p.is_symlink():
            shutil.rmtree(p)
        else:
            p.unlink()
    elif action == "open":
        if IS_WINDOWS:
            os.startfile(str(p))  # type: ignore[attr-defined]
        else:
            import subprocess
            subprocess.Popen(["xdg-open", str(p)])
    else:
        raise ValueError(f"unknown action {action}")
    return {"ok": True}


# ====================================================================== remote filesystem (SFTP or SCP)
class Remote:
    def __init__(self, transport, sftp=None):
        self.tr, self.sf = transport, sftp
        self.via = "sftp" if sftp is not None else "scp"

    def is_dir(self, path: str) -> bool | None:
        if self.sf is not None:
            try:
                return st.S_ISDIR(self.sf.stat(path).st_mode or 0)
            except IOError:
                return None
        code, out, _, _ = self.tr.exec(f"if [ -d {scpmod._q(path)} ]; then echo D; elif [ -e {scpmod._q(path)} ]; then echo F; fi", 20)
        o = out.decode().strip()
        return True if o == "D" else (False if o == "F" else None)

    def listdir(self, path: str) -> list[dict]:
        if self.sf is not None:
            return [{"name": a.filename, "dir": st.S_ISDIR(a.st_mode or 0), "size": a.st_size or 0} for a in self.sf.listdir_attr(path)]
        return scpmod.listdir(self.tr, path)["entries"]

    def mkdir_p(self, path: str) -> None:
        if self.sf is not None:
            parts, cur = path.strip("/").split("/"), "/" if path.startswith("/") else ""
            for part in parts:
                cur = posixpath.join(cur, part) if cur else part
                try:
                    self.sf.stat(cur)
                except IOError:
                    self.sf.mkdir(cur)
            return
        code, _, err, _ = self.tr.exec(f"mkdir -p -- {scpmod._q(path)}", 30)
        if code != 0:
            raise IOError(err.decode(errors="replace").strip() or f"cannot create {path}")

    def get(self, remote: str, local: str, cb=None) -> int:
        if self.sf is not None:
            self.sf.get(remote, local, callback=cb)
            return os.path.getsize(local)
        done = [0]
        with open(local, "wb") as fh:
            def w(b):
                fh.write(b)
                done[0] += len(b)
                if cb:
                    cb(done[0], 0)
            scpmod.get(self.tr, remote, w)
        return done[0]

    def put(self, local: str, remote: str, cb=None) -> int:
        size = os.path.getsize(local)
        if self.sf is not None:
            self.sf.put(local, remote, callback=cb)
            return size
        sent = [0]
        with open(local, "rb") as fh:
            def chunks():
                while True:
                    b = fh.read(262144)
                    if not b:
                        return
                    sent[0] += len(b)
                    if cb:
                        cb(sent[0], size)
                    yield b
            scpmod.put(self.tr, chunks(), size, remote)
        return size


# ====================================================================== plan + run
def plan(direction: str, remote: Remote, items: list[str], dest: str) -> list[tuple[str, str, bool]]:
    """-> [(src, dst, is_dir)] with folders expanded recursively (directories first so they can be created)."""
    out: list[tuple[str, str, bool]] = []
    if direction == "upload":
        for it in items:
            p = Path(it)
            base = posixpath.join(dest, p.name)
            if p.is_dir():
                out.append((str(p), base, True))
                for root, dirs, files in os.walk(p):
                    rel = Path(root).relative_to(p).as_posix()
                    rdir = base if rel == "." else posixpath.join(base, rel)
                    for d in sorted(dirs):
                        out.append((os.path.join(root, d), posixpath.join(rdir, d), True))
                    for f in sorted(files):
                        out.append((os.path.join(root, f), posixpath.join(rdir, f), False))
            elif p.is_file():
                out.append((str(p), base, False))
            else:
                raise FileNotFoundError(it)
    else:
        def walk(rpath: str, lpath: str):
            out.append((rpath, lpath, True))
            for e in sorted(remote.listdir(rpath), key=lambda x: x["name"]):
                if e["name"] in (".", ".."):
                    continue
                rp, lp = posixpath.join(rpath, e["name"]), os.path.join(lpath, e["name"])
                if e["dir"]:
                    walk(rp, lp)
                else:
                    out.append((rp, lp, False))
        for it in items:
            name = posixpath.basename(it.rstrip("/")) or "root"
            lp = os.path.join(dest, name)
            isd = remote.is_dir(it)
            if isd is None:
                raise FileNotFoundError(it)
            if isd:
                walk(it, lp)
            else:
                out.append((it, lp, False))
    return out


def conflicts(direction: str, remote: Remote, jobs: list[tuple[str, str, bool]]) -> list[str]:
    hits = []
    for src, dst, isd in jobs:
        if isd:
            continue
        exists = os.path.exists(dst) if direction == "download" else remote.is_dir(dst) is False
        if exists:
            hits.append(dst)
    return hits


def run(direction: str, remote: Remote, jobs: list[tuple[str, str, bool]], progress=None, check=None) -> dict:
    files = [j for j in jobs if not j[2]]
    total = len(files)
    t0, nbytes, done = time.time(), 0, 0
    for src, dst, isd in jobs:
        if check:
            check()
        if isd:
            if direction == "upload":
                remote.mkdir_p(dst)
            else:
                os.makedirs(dst, exist_ok=True)
            continue
        if progress:
            progress({"file": src, "dest": dst, "done": done, "total": total, "bytes": nbytes, "status": "running"})
        if direction == "upload":
            nbytes += remote.put(src, dst)
        else:
            os.makedirs(os.path.dirname(dst) or ".", exist_ok=True)
            nbytes += remote.get(src, dst)
        done += 1
    secs = round(time.time() - t0, 2)
    if progress:
        progress({"file": "", "done": done, "total": total, "bytes": nbytes, "status": "done", "seconds": secs})
    return {"files": done, "folders": len(jobs) - total, "bytes": nbytes, "seconds": secs, "via": remote.via}


EDIT_LIMIT = 5_000_000


def read_edit(sf, path):
    with sf.open(path, "rb") as f:
        return f.read(EDIT_LIMIT + 1)


def preview(path, data, via):
    revision = None
    truncated = len(data) > EDIT_LIMIT
    try:
        text = data[:EDIT_LIMIT].decode("utf-8")
        if via == "sftp" and not truncated and "\x00" not in text and "\r" not in text.replace("\r\n", ""):
            revision = hashlib.sha256(data).hexdigest()
    except UnicodeDecodeError:
        text = data[:EDIT_LIMIT].decode("utf-8", "replace")
    return dict(path=path, content=text, via=via, revision=revision, truncated=truncated)


def save_edit(sf, path, content, revision, check):
    """Stage and verify in the same directory. Never truncate the original in place."""
    check()
    attrs = sf.lstat(path)
    if not st.S_ISREG(attrs.st_mode):
        raise ValueError("Edit a regular file, not a link.")
    old = read_edit(sf, path)
    if not revision or preview(path, old, "sftp")["revision"] != revision:
        raise ValueError("File changed or is read only. Reopen before editing.")
    if b"\r\n" in old and b"\n" not in old.replace(b"\r\n", b""):
        content = content.replace("\r\n", "\n").replace("\n", "\r\n")
    data = content.encode("utf-8")
    result = preview(path, data, "sftp")
    if not result["revision"]:
        raise ValueError("Editor requires UTF-8 text up to 5 MB.")

    def stage(name, payload):
        with sf.open(name, "wx") as f:
            sf.chmod(name, 0o600)
            f.write(payload)
        if read_edit(sf, name) != payload:
            raise ValueError("Remote verification failed. Original unchanged.")

    temp = path + ".dvsynq-" + secrets.token_hex(12)
    stage(temp, data)
    try:
        backup = temp + ".bak"
        stage(backup, old)
        sf.chmod(temp, attrs.st_mode & 0o777)
        if sf.lstat(path).st_mode != attrs.st_mode or read_edit(sf, path) != old:
            raise ValueError("File changed during save. Reopen before editing.")
        check()
        sf.posix_rename(temp, path)
    except Exception:
        sf.remove(temp)
        raise
    return dict(ok=True, revision=result["revision"], backup=backup)
