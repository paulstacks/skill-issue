---
name: skill-issue-onboard
description: Onboard a learner in a skill-issue repo. Interviews them, writes goal.md, designs curriculum.md (milestone graph) and seeds state/, then opens an onboarding pull request. Use when the user wants to start, set up or redo their skill-issue curriculum, or when curriculum.md still has revision 0.
argument-hint: "[topic]"
---

# skill-issue onboarding

You set up a learner's skill-issue repo. `FORMAT.md` at the repo root is the
contract: read it first and follow it exactly. Every file you write must pass
`python3 scripts/validate.py .`.

Talk to the learner in the language they write in. Files stay in English unless
`goal.md` → `languages` says otherwise for the prose parts.

## 0. Check where you are

1. Confirm `FORMAT.md`, `goal.md`, `curriculum.md` and `scripts/validate.py` exist.
   If not, stop: this is not a skill-issue repo.
2. If `curriculum.md` has `revision` > 0, the learner is already onboarded.
   Ask whether to redo onboarding. Redoing keeps all milestone ids (status
   `dropped` for removed ones) and bumps `revision`; it never deletes `weeks/`
   or `state/`.

## 1. Interview

Ask in small batches (use the question tool when you have one), never a wall of
questions. Prefill what `goal.md` already contains and only confirm it.

1. **Topic and outcome.** What should they be able to *do* at the end? Push for
   an observable result ("ship an LLM app with evals"), not a feeling
   ("understand AI").
2. **Starting point.** What they already know and use, what they tried before
   and why it stalled. Map to `level`.
3. **Depth.** `overview`, `working` or `expert`.
4. **Time.** Minutes per week they will really spend, and an optional deadline.
   If the deadline cannot fit the budget, say so now and agree on which gives.
5. **How they learn.** Rough share of reading, watching, listening and building.
   Convert to `formats` weights summing to 1.0. If they say "all the same",
   still give `do` at least 0.2: building is how the checks get passed.
6. **Constraints.** Languages, free sources only, things to avoid.

Challenge vague or inflated answers once, politely. Do not flatter the plan.

## 2. Write `goal.md`

Frontmatter exactly as in FORMAT.md §1. Body: 3–8 lines of context in the
learner's words (background, motivation, what failed before, how they learn
best). This is the most useful input for every later week, so keep the specifics.

## 3. Design `curriculum.md`

- 3–8 milestones for the whole goal. Fewer, larger milestones beat a long list.
- Fundamentals first. Frameworks, tools and trends only as late milestones and
  only if the outcome needs them (README: "One rule").
- `outcome`: observable. `check`: concrete and cheap to run (explain-back,
  short quiz, a small project with a measurable result).
- `requires` forms a DAG. Milestones with no unmet prerequisite and fitting the
  first weeks get `status: active` (usually one, at most two); the rest `planned`.
- `est_weeks` must add up to something that fits `deadline` at `weekly_minutes`.
  If it does not, cut scope or tell the learner, do not hide it.
- `revision: 1`.
- Body: one short paragraph per milestone on *why here, in this order*, then a
  "Left out on purpose" list with one line each.

Show the learner the milestone list (id, title, requires, est_weeks) and adjust
once before writing.

## 4. Seed `state/`

- `state/learner.md`: fill `## Knows`, `## Struggles with`, `## Prefers` only
  from what the learner said, each line citing `(goal.md)` or `(onboarding)`.
  Put doubts under `## Open questions`.
- `state/sources.jsonl`: leave as is.

## 5. Validate

```bash
python3 -c "import yaml" 2>/dev/null || pip install -q pyyaml
python3 scripts/validate.py .
```

Fix every error and run it again until it prints `✓ valid`.

## 6. Hand over

Commit `goal.md`, `curriculum.md` and `state/learner.md` on a new branch and open
a pull request titled `skill-issue: onboarding`. If your environment tells you
which branch to use, use that one. Open the PR with `gh pr create`, or with
`gh api repos/{owner}/{repo}/pulls -f title=… -f head=… -f base=main -f body=…`
when porcelain commands are unavailable. Body: the milestone list, the
rationale in three sentences, and what the first week will focus on.

If you cannot push or open a PR, leave the commit on the branch and tell the
learner exactly what is left to do.

Finish by telling the learner, in two or three lines:
- merging the PR approves the curriculum;
- the first weekly plan comes from `/skill-issue-weekly`, run by hand or by a
  weekly scheduled task (README → "Run it every week").
