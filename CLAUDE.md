# skill-issue

A learner's repo. `FORMAT.md` is the contract for every file; read it before
changing anything here.

- `/skill-issue-onboard` sets up `goal.md` and `curriculum.md`.
- `/skill-issue-weekly` writes the next `weeks/YYYY-Www.md` and opens a PR.
- Never edit learner-owned fields (`goal.md`, `status` / `rating` / `note`
  in week files, and the text before ` → ` in `inbox.md`).
- `state/sources.jsonl` is rebuilt by `scripts/sync_sources.py`, not by hand.
- Run `python3 scripts/validate.py .` before every commit.
- `examples/` is reference material, not the learner's data.
