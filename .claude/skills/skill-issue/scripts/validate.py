#!/usr/bin/env python3
"""Validate a skill-issue learner repo against FORMAT.md v0.6.

Usage: python3 scripts/validate.py <repo-dir>
Exit code 0 = valid, 1 = errors found.
"""
import datetime as dt
import json
import re
import sys
from pathlib import Path

import yaml

LEVELS = {"none", "beginner", "intermediate", "advanced"}
DEPTHS = {"overview", "working", "expert"}
FORMATS = {"read", "watch", "listen", "do"}
MS_STATUS = {"planned", "active", "done", "dropped"}
ITEM_STATUS = {"todo", "done", "skipped"}
CREDENTIALS = {"none", "nice", "required"}
FUNDAMENTALS = {"minimal", "applied", "deep"}
INBOX_TAGS = {"course", "certificate", "video", "article", "podcast", "concept", "tool", "repo"}
INBOX_LINE = re.compile(r"^- \[([a-z]+)\] (.+?)(?: → (.+))?$")
DECISION_RE = re.compile(r"^(M\d+|\d{4}-W\d{2} R\d+|done|excursion|parked: .+|unresolved: .+)$")
PART_RE = re.compile(r"^(\d+)/(\d+)$")
EXCURSION = "excursion"
EXCURSION_MAX_MIN = 45
ITEM_FIELDS = ["url", "format", "minutes", "milestone", "why", "status", "rating", "note"]
WEEK_RE = re.compile(r"^\d{4}-W(0[1-9]|[1-4]\d|5[0-3])$")
ITEM_HEAD = re.compile(r"^## \[R(\d+)\] (.+)$")
FIELD_LINE = re.compile(r"^- ([a-z_]+):[ ]?(.*)$")

errors: list[str] = []


def err(where: str, msg: str) -> None:
    errors.append(f"{where}: {msg}")


def frontmatter(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", text, re.S)
    if not m:
        err(path.name, "missing YAML frontmatter")
        return {}, text
    try:
        data = yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError as e:
        err(path.name, f"invalid YAML: {e}")
        return {}, m.group(2)
    return data, m.group(2)


def check_goal(repo: Path) -> dict:
    p = repo / "goal.md"
    if not p.exists():
        err("goal.md", "missing")
        return {}
    g, _ = frontmatter(p)
    for f in ["topic", "outcome", "level", "depth", "weekly_minutes", "formats", "languages", "credentials"]:
        if g.get(f) in (None, "", []):
            err("goal.md", f"required field '{f}' empty")
    if g.get("level") and g["level"] not in LEVELS:
        err("goal.md", f"level must be one of {sorted(LEVELS)}")
    if g.get("depth") and g["depth"] not in DEPTHS:
        err("goal.md", f"depth must be one of {sorted(DEPTHS)}")
    if g.get("credentials") and g["credentials"] not in CREDENTIALS:
        err("goal.md", f"credentials must be one of {sorted(CREDENTIALS)}")
    it = g.get("interests")
    if it is not None and not isinstance(it, list):
        err("goal.md", "interests must be a list")
    if g.get("fundamentals") is not None and g["fundamentals"] not in FUNDAMENTALS:
        err("goal.md", f"fundamentals must be one of {sorted(FUNDAMENTALS)}")
    tl = g.get("tools")
    if tl is not None:
        if not isinstance(tl, dict) or set(tl) - {"use", "want"}:
            err("goal.md", "tools must be a map with 'use' and/or 'want'")
        else:
            for k, v in tl.items():
                if v is not None and not isinstance(v, list):
                    err("goal.md", f"tools.{k} must be a list")
    tc = g.get("target_credentials")
    if tc is not None and not isinstance(tc, list):
        err("goal.md", "target_credentials must be a list")
    wm = g.get("weekly_minutes")
    if wm is not None and (not isinstance(wm, int) or not 15 <= wm <= 1200):
        err("goal.md", "weekly_minutes must be an int between 15 and 1200")
    fm = g.get("formats") or {}
    if fm:
        bad = set(fm) - FORMATS
        if bad:
            err("goal.md", f"unknown formats {sorted(bad)}")
        if abs(sum(float(v) for v in fm.values()) - 1.0) > 0.01:
            err("goal.md", "format weights must sum to 1.0")
    dl = g.get("deadline")
    if dl not in (None, "") and not isinstance(dl, dt.date):
        err("goal.md", "deadline must be YYYY-MM-DD")
    return g


def check_curriculum(repo: Path) -> tuple[dict, int | None]:
    p = repo / "curriculum.md"
    if not p.exists():
        err("curriculum.md", "missing")
        return {}, None
    c, _ = frontmatter(p)
    rev = c.get("revision")
    if not isinstance(rev, int) or rev < 0:
        err("curriculum.md", "revision must be a non-negative int")
    ms = c.get("milestones") or []
    by_id: dict = {}
    for i, m in enumerate(ms):
        where = f"curriculum.md milestone #{i + 1}"
        for f in ["id", "title", "outcome", "check", "status"]:
            if not m.get(f):
                err(where, f"missing '{f}'")
        mid = m.get("id")
        if mid in by_id:
            err(where, f"duplicate id {mid}")
        by_id[mid] = m
        if m.get("status") and m["status"] not in MS_STATUS:
            err(where, f"status must be one of {sorted(MS_STATUS)}")
        if "credential" in m and not isinstance(m["credential"], str):
            err(where, "credential must be a string")
    for mid, m in by_id.items():
        for r in m.get("requires") or []:
            if r not in by_id:
                err("curriculum.md", f"{mid} requires unknown milestone {r}")
    # cycle check (DFS)
    state: dict = {}

    def visit(n, stack):
        if state.get(n) == 1:
            err("curriculum.md", f"cycle in requires: {' -> '.join(stack + [n])}")
            return
        if state.get(n) == 2 or n not in by_id:
            return
        state[n] = 1
        for r in by_id[n].get("requires") or []:
            visit(r, stack + [n])
        state[n] = 2

    for n in by_id:
        visit(n, [])
    return by_id, rev


def check_week(path: Path, milestones: dict) -> None:
    where = f"weeks/{path.name}"
    w, body = frontmatter(path)
    if str(w.get("week")) != path.stem:
        err(where, f"week '{w.get('week')}' does not match file name")
    if not WEEK_RE.match(path.stem):
        err(where, "file name must be YYYY-Www")
    for f in ["budget_minutes", "generated_by", "curriculum_revision"]:
        if w.get(f) in (None, ""):
            err(where, f"required field '{f}' missing")
    items: list[dict] = []
    cur = None
    for ln, line in enumerate(body.splitlines(), 1):
        h = ITEM_HEAD.match(line)
        if h:
            cur = {"_id": f"R{h.group(1)}", "_line": ln}
            items.append(cur)
            continue
        if line.startswith("## "):
            err(where, f"line {ln}: heading is not an item block '## [R<n>] Title'")
            cur = None
            continue
        f = FIELD_LINE.match(line)
        if f and cur is not None:
            cur[f.group(1)] = f.group(2).strip()
    if not items:
        err(where, "no items")
    ids = [i["_id"] for i in items]
    if len(ids) != len(set(ids)):
        err(where, "duplicate item ids")
    total = 0
    excursions = [it for it in items if it.get("milestone") == EXCURSION]
    if len(excursions) > 1:
        err(where, "at most one excursion item per week")
    for it in items:
        iw = f"{where} [{it['_id']}]"
        missing = [k for k in ITEM_FIELDS if k not in it]
        if missing:
            err(iw, f"missing fields {missing}")
        if it.get("format") and it["format"] not in FORMATS:
            err(iw, f"format must be one of {sorted(FORMATS)}")
        try:
            minutes = int(it.get("minutes", "x"))
        except ValueError:
            err(iw, "minutes must be an integer")
            minutes = 0
        ms = it.get("milestone")
        if ms == EXCURSION:
            if minutes > EXCURSION_MAX_MIN:
                err(iw, f"excursion must be ≤ {EXCURSION_MAX_MIN} minutes")
        else:
            total += minutes
        part = it.get("part")
        if part:
            pm = PART_RE.match(part)
            if not pm or not 1 <= int(pm.group(1)) <= int(pm.group(2)):
                err(iw, "part must be n/m with 1 ≤ n ≤ m")
        if ms == EXCURSION:
            pass
        elif ms and ms not in milestones:
            err(iw, f"unknown milestone {ms}")
        elif ms and milestones[ms].get("status") not in ("active", "planned"):
            err(iw, f"milestone {ms} is not active/planned")
        if it.get("status") and it["status"] not in ITEM_STATUS:
            err(iw, f"status must be one of {sorted(ITEM_STATUS)}")
        r = it.get("rating", "")
        if r and (not r.isdigit() or not 1 <= int(r) <= 5):
            err(iw, "rating must be 1-5 or empty")
        if it.get("url") and not it["url"].startswith(("http://", "https://")):
            err(iw, "url must be http(s)")
    budget = w.get("budget_minutes")
    if isinstance(budget, int) and total > budget * 1.1:
        err(where, f"items total {total} min exceeds budget {budget} (+10%)")


def check_inbox(repo: Path, milestones: dict) -> None:
    p = repo / "inbox.md"
    if not p.exists():
        return
    for ln, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
        if not line.startswith("- "):
            continue
        where = f"inbox.md line {ln}"
        m = INBOX_LINE.match(line)
        if not m:
            err(where, "entry must look like '- [tag] Title | url | note → decision'")
            continue
        tag, rest, decision = m.groups()
        if tag not in INBOX_TAGS:
            err(where, f"tag must be one of {sorted(INBOX_TAGS)}")
        parts = [s.strip() for s in re.split(r"\s*\|\s*", rest)]
        if len(parts) > 3:
            err(where, "at most title | url | note")
        if len(parts) > 1 and parts[1] and not parts[1].startswith(("http://", "https://")):
            err(where, "second field must be an http(s) url (leave it empty for none)")
        if decision is not None:
            decision = decision.strip()
            if not DECISION_RE.match(decision):
                err(where, f"unknown decision '{decision}'")
            elif decision.startswith("M") and decision not in milestones:
                err(where, f"unknown milestone {decision}")


def check_sources(repo: Path) -> None:
    p = repo / "state" / "sources.jsonl"
    if not p.exists():
        err("state/sources.jsonl", "missing")
        return
    for ln, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            o = json.loads(line)
        except json.JSONDecodeError:
            err("state/sources.jsonl", f"line {ln}: invalid JSON")
            continue
        for f in ["url", "title", "format", "week", "item"]:
            if f not in o:
                err("state/sources.jsonl", f"line {ln}: missing '{f}'")


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    repo = Path(sys.argv[1])
    check_goal(repo)
    milestones, _ = check_curriculum(repo)
    for wk in sorted((repo / "weeks").glob("*.md")) if (repo / "weeks").exists() else []:
        check_week(wk, milestones)
    check_inbox(repo, milestones)
    check_sources(repo)
    if not (repo / "state" / "learner.md").exists():
        err("state/learner.md", "missing")
    if errors:
        print(f"✗ {len(errors)} error(s)")
        for e in errors:
            print("  -", e)
        return 1
    print("✓ valid (skill-issue format v0.6)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
