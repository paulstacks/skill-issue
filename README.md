# skill-issue

**why learn random AI stuff when you can actually learn AI**

A personal curriculum that rebuilds itself every week.

Tell it your goal, your weekly time and how you learn — reading, video, audio
or building. Drop in the courses, certificates and videos you have been
collecting. It sorts them, designs a path of milestones, and every Monday
plans your week: what to read, watch and build next, each with a reason why.

You tick things off, rate them and leave a note. That is how it learns what
works for you.

> Status: early. Format v0.3, the skill and the app are in; first real weeks are being run.

### One rule

Not every new framework, model or AI trend deserves your attention.

Foundations come first. New developments, and items from your own list, make
it into your plan only when they move *your* path forward — and it says why.

- Fundamentals before frameworks.
- Engineering before prompt tricks.
- Evidence before hype.
- Depth before speed.

### How it works

```
you ──► /skill-issue onboard ──► your private app: goal · curriculum · inbox
                                        │
           every Monday ◄───────────────┘
  ratings + notes + inbox ─► research ─► rank ─► next week in the app
```

Your app has four parts:

| Part | What you do there |
|---|---|
| This week | tick off, rate 1–5, leave a note; accept or reject the plan |
| Inbox | add courses, certificates, videos, articles; see where each one went |
| Curriculum | milestones, prerequisites, certificates; accept or reject proposed changes |
| About you | what Claude thinks you know and struggle with; correct it |

The app is private to you. No GitHub account needed.

### Get started

1. Make the skill available:
   - **Claude Code:** open this repository; the skill is in
     [`.claude/skills/skill-issue`](.claude/skills/skill-issue).
   - **claude.ai:** zip the `.claude/skills/skill-issue` folder and upload it
     as a skill in your settings.
2. Run `/skill-issue onboard`. It interviews you, sorts your list, proposes a
   curriculum and creates your app.
3. Run `/skill-issue weekly` once for your first week, then let it run every
   Monday as a scheduled task (onboarding offers to set that up).

### Where your data lives

Your choice, same data model ([FORMAT.md](.claude/skills/skill-issue/FORMAT.md)):

- **The skill-issue app** (default): a private page on claude.ai with its own storage.
- **Files** in a folder or repo — also the export format.
- **A tool you already use** through its connector: Notion, Google Drive,
  ClickUp, Asana, Trello. Check its API limits; a weekly run needs a few dozen calls.

The format is plain data, so other models and harnesses can run the same plan.

### Costs

Runs count against your Claude plan's usage. A weekly run reads your data, does
a handful of web searches and writes one week.

### Check the example

```bash
pip install pyyaml
python3 .claude/skills/skill-issue/scripts/validate.py examples/ai-engineering
```

**Learn the fundamentals, build the skills and understand the technology you are using.**
