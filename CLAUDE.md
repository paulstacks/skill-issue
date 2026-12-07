# skill-issue

The source of the skill-issue skill. Learner data does not live here.

- The skill is `.claude/skills/skill-issue/`: `SKILL.md` (router, principles,
  storage), `onboard.md`, `weekly.md`, `FORMAT.md` (the data contract),
  `assets/app.html` (the learner's app), `scripts/` (files-mode validator and
  sources sync).
- The skill folder must stay self-contained: it is also uploaded on its own as
  an account skill. Reference only files inside it.
- Changing the app: bump the `skill-issue-app` meta tag so weekly runs
  republish existing apps.
- Changing data fields: update FORMAT.md (version + migration note), the
  validator, the app, and `examples/`.
- Check: `python3 .claude/skills/skill-issue/scripts/validate.py examples/ai-engineering`.
- `examples/` and `templates/` are reference material, not anyone's data.
