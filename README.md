# skill-issue

**why learn random AI stuff when you can actually learn AI**

A personal AI engineering curriculum that rebuilds itself every week.

Fork this repo, tell it your goal, your weekly time and how you learn — reading,
video, audio or building. Every Monday an agent reviews what you did, researches
what's new, and opens a pull request with next week's plan: papers, courses,
talks and hands-on projects, each with a reason why it's next.

You merge, comment or reject. That review is how it learns what works for you.

> Status: early. Format spec v0.2, onboarding and weekly skills are in; first real weeks are being run.

### One rule

Not every new framework, model or AI trend deserves your attention.

Foundations come first. New developments make it into your plan only when they
move *your* path forward — and the PR says why.

- Fundamentals before frameworks.
- Engineering before prompt tricks.
- Evidence before hype.
- Depth before speed.

### How it works

```
goal.md ──► onboarding ──► curriculum.md   (milestones + prerequisites)
                               │
           every Monday ◄──────┘
  your feedback in weeks/ ─► research ─► rank ─► PR: weeks/YYYY-Www.md
```

| File | What | Who edits |
|---|---|---|
| `goal.md` | goal, level, weekly minutes, format mix, certificates | you |
| `inbox.md` | courses, certificates, videos, articles you collected | you add, agent decides where they fit |
| `curriculum.md` | milestone graph | agent, via PR |
| `weeks/` | one plan per week; tick off and rate items | agent creates, you fill in |
| `state/` | what the agent thinks you know + every source it ever recommended | agent, via PR |
| `skill-issue.yml` | runner, model, schedule, items per week | you |

Formats are specified in [FORMAT.md](FORMAT.md) and are model-agnostic.
Claude runs it today; any runner that honours the format can replace it.

See [`examples/ai-engineering`](examples/ai-engineering) for a filled-in repo.

### Get started

1. Fork this repo (private is fine) and open it in [Claude Code](https://claude.ai/code).
   Optional: drop what you already collected into `inbox.md`.
2. Run `/skill-issue-onboard`. It interviews you, writes `goal.md` and
   `curriculum.md`, and opens a PR. Merge it to approve the curriculum.
3. Run `/skill-issue-weekly` once by hand to get your first week.

The skills live in [`.claude/skills/`](.claude/skills), so every Claude Code
session in your fork has them. Nothing to install.

### Run it every week

In Claude Code on the web, create a **scheduled task** on your fork:
weekly, Monday morning, prompt `/skill-issue-weekly`. Each run starts a fresh
session, opens the week's PR and stops if that week already exists.
It runs on your Claude plan; no API key needed. See the
[Claude Code on the web docs](https://code.claude.com/docs/en/claude-code-on-the-web).

### Costs

Each run counts against your Claude plan's usage. A weekly run reads a few
files and does a handful of web searches; `max_items` in `skill-issue.yml` keeps it small.

### Validate

```bash
pip install pyyaml
python3 scripts/validate.py examples/ai-engineering
python3 scripts/sync_sources.py .   # rebuild state/sources.jsonl from weeks/
```

**Learn the fundamentals, build the skills and understand the technology you are using.**
