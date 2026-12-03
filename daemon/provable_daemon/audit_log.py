"""Append-only, hash-chained audit log (A12).

🤖 Claude draft (not Rees's words).

Each entry stores the SHA-256 of the previous entry, so editing or deleting any entry
breaks every hash after it. `verify()` re-walks the chain. The class offers no way to
edit or remove an entry; a file on disk can still be tampered with, which `verify()`
then detects.
"""

from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path
from typing import Any, Iterator, Optional

GENESIS = "0" * 64


def _digest(prev: str, seq: int, kind: str, body: dict[str, Any]) -> str:
    payload = json.dumps({"prev": prev, "seq": seq, "kind": kind, "body": body}, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


class AuditLog:
    def __init__(self, path: Optional[Path] = None) -> None:
        self._entries: list[dict[str, Any]] = []
        self._path = Path(path) if path else None
        if self._path and self._path.exists():
            with self._path.open(encoding="utf-8") as fh:
                self._entries = [json.loads(line) for line in fh if line.strip()]
            ok, bad = self.verify()
            if not ok:
                raise ValueError(f"A12: audit log at {self._path} fails verification at entry {bad}")

    @property
    def head(self) -> str:
        return self._entries[-1]["hash"] if self._entries else GENESIS

    def append(self, kind: str, body: dict[str, Any]) -> dict[str, Any]:
        body = copy.deepcopy(body)  # later edits to the caller's dict can't reach the chain
        seq = len(self._entries)
        prev = self.head
        entry = {"seq": seq, "prev": prev, "kind": kind, "body": body, "hash": _digest(prev, seq, kind, body)}
        self._entries.append(entry)
        if self._path:
            with self._path.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps(entry, sort_keys=True, ensure_ascii=False) + "\n")
        return copy.deepcopy(entry)

    def __iter__(self) -> Iterator[dict[str, Any]]:
        return iter(copy.deepcopy(self._entries))  # deep copies: callers can't edit the chain

    def __len__(self) -> int:
        return len(self._entries)

    def verify(self) -> tuple[bool, Optional[int]]:
        """Return (True, None) if the chain is intact, else (False, index of first bad entry)."""
        prev = GENESIS
        for i, e in enumerate(self._entries):
            if e.get("seq") != i or e.get("prev") != prev:
                return False, i
            if e.get("hash") != _digest(prev, i, e["kind"], e["body"]):
                return False, i
            prev = e["hash"]
        return True, None
