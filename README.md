# skill-issue

**why learn random AI stuff when you can actually learn AI**

A personal AI engineering curriculum that rebuilds itself every week.

Fork this repo, tell it your goal, your weekly time and how you learn — reading,
video, audio or building. Every Monday an agent reviews what you did, researches
what's new, and opens a pull request with next week's plan: papers, courses,
talks and hands-on projects, each with a reason why it's next.

You merge, comment or reject. That review is how it learns what works for you.

> Status: early. Format spec v0.1 and example are in; the onboarding skill and the weekly runner are next.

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
| `goal.md` | goal, level, weekly minutes, format mix | you |
| `curriculum.md` | milestone graph | agent, via PR |
| `weeks/` | one plan per week; tick off and rate items | agent creates, you fill in |
| `state/` | what the agent thinks you know + every source it ever recommended | agent, via PR |
| `skill-issue.yml` | model, schedule, cost cap per run | you |

Formats are specified in [FORMAT.md](FORMAT.md) and are model-agnostic.
Claude runs it today; any runner that honours the format can replace it.

See [`examples/ai-engineering`](examples/ai-engineering) for a filled-in repo.

### Costs

Bring your own API key. Each weekly run stops at `max_cost_usd` in `skill-issue.yml`.

### Validate

```bash
pip install pyyaml
python3 scripts/validate.py examples/ai-engineering
```

**Learn the fundamentals, build the skills and understand the technology you are using.**
