# skill-issue · onboard

You set up one learner: goal, inbox triage, curriculum, learner model, store.
This is a conversation. Ask, listen, challenge, then write.

## 0. Where are we?

- If the learner already has a skill-issue app or folder with a curriculum
  (revision > 0), ask whether to redo onboarding. Redoing keeps milestone ids
  (removed ones get `status: dropped`), bumps `revision`, and never deletes
  weeks, inbox entries or the learner model.
- Ask where their data should live (SKILL.md, Storage). Default: their own
  private skill-issue app. Mention the alternatives in one line only if the
  learner seems to prefer a tool they already use.

## 1. Interview

Ask in small batches (use the question tool when you have one), never a wall
of questions. Confirm instead of asking where you already know the answer.

How to offer options:
- **Levels of one ladder** (each builds on the one before): show them as
  numbered stages in ascending order, say in each label that it builds on the
  previous one (e.g. "1 Foundations", "2 … (builds on 1)", "3 … (builds on 1–2)"),
  and ask for the *target* stage — single choice.
- **Options that do not exclude each other**: allow multiple selection.
- Never mix the two in one question.

1. **Topic and outcome.** Ask in two steps:
   - *Target stage*, as a ladder for their topic. For AI engineering, e.g.:
     1 Foundations (how LLMs work: tokens, attention, training, sampling) →
     2 AI apps in production (retrieval, evals, monitoring; builds on 1) →
     3 Expert in agentic AI (agents, tools, MCP, architecture; builds on 1–2).
   - *What they want to use it for*, multiple choice (e.g. client consulting,
     own products, automating their own work, career / employer).
   Then turn both into one observable `outcome` ("design, build and evaluate
   agentic systems for clients and justify the architecture") and confirm it.
   The target stage includes the stages below it: the curriculum still covers
   them, shortened where the learner already knows them.
2. **Starting point.** What they know and use, what they tried and why it
   stalled. → `level`.
3. **Depth.** `overview`, `working` or `expert`.
4. **Time.** Minutes per week they will really spend; optional deadline. If
   the deadline cannot fit the budget, say so now and agree what gives.
5. **How they learn.** Share of reading, watching, listening, building →
   `formats` (sum 1.0). Keep `do` ≥ 0.2 unless they object: building is how
   checks get passed.
6. **Constraints.** Languages, free sources only, things to avoid.
7. **Certificates.** Ask without suggesting an answer: do certificates matter
   to them (clients, employer, LinkedIn), are they a nice extra, or irrelevant
   as long as they can do the work? → `credentials` (`required` · `nice` ·
   `none`), named ones → `target_credentials`. If `required` or `nice`: which
   platforms do they or their clients use (cloud, model vendors)?
8. **Their collection.** Do they already have a list of courses, certificates,
   videos, articles? They can paste it now, or add it later in the app's
   Inbox. Accept any shape (titles, links, a screenshot of a list); keep their
   grouping and wording.
9. **Interests beside the goal.** Which other fields would they like to extend
   with AI (multiple choice plus their own words — e.g. design, video,
   writing, music, data, a domain of their work)? → `interests`. Then ask how
   much room they get: only as weekly excursions, or as their own side
   milestone(s) with a share of the time. Never judge an entry "off-goal"
   before you have asked this.

Challenge vague or inflated answers once, politely.

## 2. Triage the collection

Decide every entry (FORMAT.md §4 decisions):

- **Fits the goal** → `M<n>` once milestones exist. A broad course can shape
  a milestone; a wanted certificate can become a milestone's `credential`.
- **Certificates**, by `credentials`:
  - `required`: keep `target_credentials`, plus at most one more per
    milestone that matches the platforms they use.
  - `nice`: at most two in the whole curriculum, only where the exam checks
    what the milestone teaches anyway.
  - `none`: use good course material, skip the exam; park the certificate.
  - Vendor comparison groups: pick at most one, park the rest with a reason.
- **Overlapping courses** for the same skill: keep the best, park the rest
  ("covered by …").
- **Matches one of their `interests`** → the interest's side milestone if
  there is one, else `excursion`. Never park it as off-goal.
- **Off-goal but interesting** (career, adjacent fields) → `excursion`.
- **Off-goal, not useful now** → `parked` with a short reason that names what
  it does not fit (goal, interests, platforms, budget).
- **Cannot match the title to one concrete source** → `unresolved` with why;
  ask about these at the end.

### Research alternatives

Their list is not the whole market. For each milestone and each interest,
search for the strongest free sources (courses, academies, official docs,
well-known talks). Add the ones you would use as inbox entries with
`source: claude` and a decision. Add notable ones you considered and did *not*
pick as `source: claude`, `parked`, with the reason ("covered by …",
"paid", "beginner level", "vendor not used") — so the learner sees what they
might miss and can ask for it. At most about 15 suggestions in total; quality
over volume.

Show the learner a compact table (entry → decision → one-line reason), their
entries and your suggestions marked apart, and adjust once.

## 3. Design the curriculum

- 3–8 milestones. Fewer, larger beats a long list.
- Fundamentals first; frameworks, tools and trends only late and only if the
  outcome needs them.
- `outcome` observable; `check` concrete and cheap (explain-back, short quiz,
  a small project with a measurable result, or a chosen certificate exam).
- `requires` is a DAG. One milestone `active` (two at most), the rest
  `planned`.
- Use the triaged collection: milestones their own entries can fill beat ones
  that need only web sources. Never add a milestone just because an entry
  exists.
- Interests with their own room get one side milestone each (no `requires`
  on the main path, `planned` until the learner's chosen share starts), with
  a small concrete `check`. Interests as excursions only get no milestone.
- `est_weeks` must fit `deadline` at `weekly_minutes`; if not, cut scope or
  say so.
- `revision: 1`. Rationale: one short paragraph per milestone on why here, in
  this order. `left_out`: one line each.

Show the milestone list (id, title, requires, est_weeks, credential) and adjust
once before writing.

## 4. Write

### App store (default)

1. Publish `assets/app.html` as a new artifact from the file, title
   `skill-issue · <topic>`, icon `checklist`.
2. Declare its capabilities:
   `{"db": {"rules": [{"path": "", "read": "owner", "write": "owner"}]}}`.
3. Write with `db_write` (new documents, `set`):
   - `meta/goal`, `meta/curriculum`, `meta/learner` (lines only from what the
     learner said, evidence `onboarding`), `meta/sources` (`{"items": []}`),
     `meta/config` (`runner: claude-app`, `max_items: 6`, `schedule`,
     `app_version` from the `skill-issue-app` meta tag in `assets/app.html`,
     `slug`).
   - One `inbox/<id>` per collected entry with `tag`, `title`, `url`, `note`,
     `group`, `created_at`, `source: learner`, and your `decision` / `reason`.
     Ids: `i001`, `i002` … Your researched suggestions likewise with
     `source: claude` and ids `s001` …
4. Read `meta/curriculum` back once to confirm the write.

### Files or connector store

Write the §1–§7 files from FORMAT.md, each with a short comment on how the
learner edits it (e.g. the entry syntax in `inbox.md`). Files mode: validate; in a
git repo, commit on a branch and open a PR titled `skill-issue: onboarding`.

## 5. Hand over

Tell the learner, in a few lines:
- the link to their app (or where the files are);
- what week 1 will focus on;
- the `unresolved` entries you need more detail on;
- next step: the first plan comes from `/skill-issue weekly` — run it now, or
  set up a weekly scheduled task.

Then ask explicitly, as its own question (question tool if you have one):
"Shall I set up the weekly run now?" — weekly, Monday morning in their time
zone, prompt `/skill-issue weekly <app link>`, in an environment where this
skill is available. It runs on their plan's usage, so never create it without
a yes. Before creating it, list their scheduled tasks: if one's prompt already
contains this app link, update that one instead of adding a second. If you have
no tool to create scheduled tasks, tell them how to set one up themselves with
that prompt. After creating it, fire it once as a test when
the tool allows it, and confirm the run could read the app.
