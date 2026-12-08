#!/usr/bin/env python3
"""Rebuild state/sources.jsonl from weeks/*.md (FORMAT.md §6).

Every item ever planned gets one line; status and rating are taken from the
week file, so the learner's latest feedback is always reflected. Lines whose
week file no longer exists are kept unchanged.

Usage: python3 scripts/sync_sources.py <repo-dir>
"""
import json
import re
import sys
from pathlib import Path

ITEM_HEAD = re.compile(r"^## \[(R\d+)\] (.+)$")
FIELD_LINE = re.compile(r"^- ([a-z_]+):[ ]?(.*)$")


def parse_week(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n.*?\n---\n?(.*)$", text, re.S)
    body = m.group(1) if m else text
    items, cur = [], None
    for line in body.splitlines():
        h = ITEM_HEAD.match(line)
        if h:
            cur = {"item": h.group(1), "title": h.group(2).strip()}
            items.append(cur)
            continue
        if line.startswith("## "):
            cur = None
            continue
        f = FIELD_LINE.match(line)
        if f and cur is not None:
            cur[f.group(1)] = f.group(2).strip()
    out = []
    for it in items:
        rating = it.get("rating", "")
        out.append({
            "url": it.get("url", ""),
            "title": it["title"],
            "format": it.get("format", ""),
            "week": path.stem,
            "item": it["item"],
            "milestone": it.get("milestone", ""),
            "part": it.get("part") or None,
            "status": it.get("status", "todo") or "todo",
            "rating": int(rating) if rating.isdigit() else None,
        })
    return out


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    repo = Path(sys.argv[1])
    src = repo / "state" / "sources.jsonl"
    entries: dict[tuple, dict] = {}
    if src.exists():
        for line in src.read_text(encoding="utf-8").splitlines():
            if line.strip():
                o = json.loads(line)
                entries[(o.get("week"), o.get("item"))] = o
    weeks_dir = repo / "weeks"
    for wk in sorted(weeks_dir.glob("*.md")) if weeks_dir.exists() else []:
        for o in parse_week(wk):
            entries[(o["week"], o["item"])] = o
    def key(k):
        week, item = k
        return (str(week), int(re.sub(r"\D", "", str(item)) or 0))
    lines = [json.dumps(entries[k], ensure_ascii=False) for k in sorted(entries, key=key)]
    src.parent.mkdir(parents=True, exist_ok=True)
    src.write_text("".join(l + "\n" for l in lines), encoding="utf-8")
    print(f"state/sources.jsonl: {len(lines)} entries")
    return 0


if __name__ == "__main__":
    sys.exit(main())
