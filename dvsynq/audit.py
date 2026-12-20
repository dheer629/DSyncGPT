"""Local managed-action journal. Verify an offline copy with python -m dvsynq.audit PATH."""
import datetime as dt
import hashlib
import json
import os
import threading
from pathlib import Path


def encode(row):
    return json.dumps(row, sort_keys=True, separators=(",", ":")).encode("ascii")


def verify(path):
    previous = "0" * 64
    with Path(path).open("rb") as stream:
        for number, line in enumerate(stream, 1):
            row = json.loads(line)
            digest = row.pop("digest")
            if (not line.endswith(b"\n") or row.get("previous") != previous
                    or hashlib.sha256(encode(row)).hexdigest() != digest):
                raise ValueError(f"Invalid audit record {number}")
            previous = digest
    return previous


class Journal:
    def __init__(self, root):
        self.path = Path(root) / "managed-audit.jsonl"
        self.lock = threading.Lock()
        self.path.touch(mode=0o600, exist_ok=True)
        self.previous = verify(self.path)
        self.size = self.path.stat().st_size

    def record(self, event, **fields):
        with self.lock:
            row = dict(fields, event=event, previous=self.previous, utc=dt.datetime.now(dt.timezone.utc).isoformat())
            row["digest"] = hashlib.sha256(encode(row)).hexdigest()
            line = encode(row) + b"\n"
            with self.path.open("r+b") as stream:
                if stream.seek(0, os.SEEK_END) != self.size:
                    raise ValueError("Audit file changed. Check the journal before continuing.")
                stream.write(line)
                stream.flush()
                os.fsync(stream.fileno())
            self.previous = row["digest"]
            self.size += len(line)


if __name__ == "__main__":
    import sys
    print(verify(sys.argv[1]))
