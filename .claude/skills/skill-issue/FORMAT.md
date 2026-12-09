# skill-issue format — v0.4

This is the data contract. Any runner (Claude today, other models or harnesses
later) must read and write exactly this data. Nothing else holds state.

It can be stored in two ways, with the same fields and the same ownership:

- **App storage** (default, §8): documents in the learner's private skill-issue
  app on claude.ai. The learner ticks, rates and comments in the app.
- **Files** (§1–§7): Markdown and JSONL files in a folder (a repo, a Drive
  folder, a local directory). Also the export format, and the base for
  connector-backed stores such as Notion, ClickUp, Asana or Trello.

## Ownership

| File | Owner | Changed how |
|---|---|---|
| `goal.md` | learner | edited directly |
| `inbox.md` | learner writes entries, agent appends decisions | entries edited directly; decisions via PR |
| `curriculum.md` | agent proposes, learner approves | only via pull request |
| `weeks/YYYY-Www.md` | agent creates, learner fills feedback fields | new file via PR; feedback edited directly |
| `state/learner.md` | agent | via PR, readable by learner |
| `state/sources.jsonl` | `scripts/sync_sources.py` | rebuilt from `weeks/`, via PR |
| `skill-issue.yml` | learner | runner config, edited directly |

Rule: the agent never edits learner-owned fields. The learner's merge, rejection
or comments on the weekly PR are feedback too.

---

## 1. `goal.md`

YAML frontmatter + free-text body (context, motivation, what was tried before).

| Field | Type | Required | Notes |
|---|---|---|---|
| `topic` | string | yes | e.g. "AI automation consulting" |
| `outcome` | string | yes | what the learner can *do* when finished |
| `level` | enum | yes | `none` · `beginner` · `intermediate` · `advanced` |
| `depth` | enum | yes | `overview` · `working` · `expert` |
| `weekly_minutes` | int | yes | time budget per week, 15–1200 |
| `formats` | map | yes | weights for `read`, `watch`, `listen`, `do`; must sum to 1.0 |
| `languages` | list | yes | ISO codes, e.g. `[en, de]` |
| `deadline` | date | no | YYYY-MM-DD |
| `free_only` | bool | no | default `false`; `true` excludes paywalled sources |
| `avoid` | list | no | sources, authors or topics to exclude |
| `credentials` | enum | yes | `none` · `nice` · `required` — how much certificates matter to the learner |
| `target_credentials` | list | no | certificates the learner names explicitly |
| `fundamentals` | enum | no | `minimal` · `applied` · `deep` — how far into how models work inside (architecture, training, maths) the learner goes |
| `tools` | map | no | `use`: tools in use, `want`: tools to learn; lists of names, e.g. `{use: [n8n, Supabase], want: [LangGraph, Ollama]}` |
| `interests` | list | no | fields beside the goal the learner wants to extend with AI, e.g. `["UI design", "3D animation"]` |

## 2. `curriculum.md`

Frontmatter holds the milestone graph; body holds the rationale.
`requires` makes it a DAG — the basis for a later graph view.

| Field | Type | Required |
|---|---|---|
| `revision` | int | yes, incremented on every accepted change |
| `milestones` | list | yes, ≥1 |

Each milestone:

| Field | Type | Required | Notes |
|---|---|---|---|
| `id` | string | yes | `M1`, `M2`, … unique, never reused |
| `title` | string | yes | |
| `outcome` | string | yes | observable result |
| `check` | string | yes | how mastery is verified (quiz, project, explain-back) |
| `requires` | list | no | ids of prerequisite milestones; no cycles |
| `status` | enum | yes | `planned` · `active` · `done` · `dropped` |
| `est_weeks` | int | no | |
| `credential` | string | no | certificate whose exam is (part of) the `check` |

Structure is stable; items change weekly. Dropping a milestone sets
`status: dropped` with a reason in the body — ids are never deleted.

## 3. `weeks/YYYY-Www.md`

ISO week in the file name, e.g. `weeks/2026-W50.md`.

Frontmatter:

| Field | Type | Required | Notes |
|---|---|---|---|
| `week` | string | yes | must match file name |
| `budget_minutes` | int | yes | copied from goal at generation time |
| `generated_by` | string | yes | runner + model, e.g. `claude-code/claude-opus-5-5` |
| `curriculum_revision` | int | yes | revision the week was planned against |
| `changes` | string | no | one paragraph: what changed vs. last week and why |

Body: one block per item. Strict shape, parseable line by line, editable in the
GitHub web editor on a phone:

```markdown
## [R1] Title of the piece
- url: https://…
- format: read
- minutes: 25
- milestone: M2
- why: one sentence on why this, now, for this learner
- part: 1/4
- status: todo
- rating:
- note:
```

- Item id: `[R<n>]`, unique within the week.
- `format`: `read` · `watch` · `listen` · `do`.
- `minutes`: integer; the sum of all non-excursion items must stay within `budget_minutes` (+10 %).
- `milestone`: an `id` from `curriculum.md` with status `active` or `planned`, or
  `excursion` (see below).
- `part`: optional, `n/m`. Splits a long course over several weeks; the same
  `url` may then appear again in later weeks with the next part.
- **Excursion:** at most one item per week with `milestone: excursion`. Optional
  for the learner, ≤ 45 minutes, not counted in the budget. Only offered when it
  fits this week (see weekly.md); comes from `inbox.md`.
- **Learner fields:** `status` (`todo` · `done` · `skipped`), `rating` (1–5 or empty),
  `note` (free text or empty). The agent writes them empty / `todo` and never changes them afterwards.

## 4. `inbox.md`

Optional. The learner's own collection: courses, certificates, videos, articles,
concepts. Headings group entries; one entry per line:

```markdown
## Anthropic Academy
- [course] Claude Code 101
- [certificate] Claude Certified Architect | https://… | for client credibility → M4
- [article] How to engineer luck → excursion
```

- `[tag]`: `course` · `certificate` · `video` · `article` · `podcast` · `concept` · `tool` · `repo`.
- Then the title, optionally ` | url` and ` | note`, separated by ` | `.
- Everything before ` → ` belongs to the learner. The agent only appends or
  updates one decision after ` → `:

| Decision | Meaning |
|---|---|
| `→ M<n>` | assigned to a milestone, not yet scheduled |
| `→ YYYY-Www R<n>` | scheduled in that week (latest part, if split) |
| `→ done` | finished, according to the week file |
| `→ excursion` | not part of the goal, may be offered as an excursion |
| `→ parked: <reason>` | not now, with a reason (off-goal, redundant, superseded …) |
| `→ unresolved: <reason>` | title could not be matched to a source |

New lines without ` → ` are triaged on the next run. To have a decision
reconsidered, delete it (and the arrow). Entries Claude researched and added
go under the heading `## Suggested by Claude`.

## 5. `state/learner.md`

The agent's model of the learner, in plain Markdown, so the learner can read
and correct it. Sections: `## Knows`, `## Struggles with`, `## Prefers`,
`## Open questions`. Each line cites its evidence (week + item id, `explain-back <week> <item>`
from review mode, or PR comment).
No inferences without evidence.

## 6. `state/sources.jsonl`

One JSON object per line, one line per recommendation ever made. Prevents repeats
and lets the agent learn which source types work. Derived data: rebuilt from
`weeks/*.md` by `scripts/sync_sources.py`, never edited by hand.

```json
{"url": "https://…", "title": "…", "format": "read", "week": "2026-W50", "item": "R1", "milestone": "M2", "part": null, "status": "done", "rating": 4}
```

`status` and `rating` reflect the week file at the last sync (`rating` is `null` when empty).
Lines whose week file no longer exists are kept.

## 7. `skill-issue.yml`

Runner config, kept apart from the goal so the goal stays model-agnostic.

```yaml
runner: claude-code-web  # where the weekly run happens
model: claude-opus-5-5
search: web              # provider name; runner-specific
schedule: "0 6 * * 1"    # cron, UTC
max_items: 6
```

| Field | Required | Notes |
|---|---|---|
| `runner` | yes | `claude-app` (app storage, §8), `claude-code-web` / `claude-code` (files), or `<connector>` (e.g. `notion`) |
| `model` | no | model the runner should use, if it lets you choose |
| `search` | no | search provider; runner-specific |
| `schedule` | no | cron, UTC. Documents the schedule; the runner's own scheduler is authoritative |
| `max_items` | yes | upper bound of items per week |
| `max_cost_usd` | no | only for runners billed per API call; the run stops above it |

## 8. App storage

One private artifact per learner, built from
`assets/app.html` in this folder. Its database holds:

| Path | Fields | Written by |
|---|---|---|
| `meta/goal` | all `goal.md` fields, plus `context` (the body text) | onboarding (with the learner) |
| `meta/curriculum` | `revision`, `milestones` (§2), `rationale`, `left_out` (list of strings) | onboarding; agent for status changes; the app when the learner accepts a proposal |
| `meta/proposal` | `status` (`pending` · `accepted` · `rejected`), `reason`, `revision`, `milestones`, `rationale`, `left_out`, `created_at`, `decided_at` | agent creates; the app sets `status` |
| `meta/learner` | `knows`, `struggles`, `prefers`, `open_questions`: lists of `{text, evidence}` | agent |
| `meta/sources` | `items`: list of §6 objects | agent, rebuilt each run |
| `meta/config` | §7 fields, plus `app_version`, `slug` | onboarding, agent |
| `weeks/<YYYY-Www>` | §3 frontmatter fields, plus `review: {state, comment, at}` | agent; `review` by the app |
| `weeks/<YYYY-Www>/items/<R1>` | §3 item fields, plus `order` (int) | agent creates; `status`, `rating`, `note` by the app |
| `inbox/<id>` | `tag`, `title`, `url`, `note`, `group`, `created_at`, `source` (`learner` · `claude`), `request` (`include`); `decision`, `reason`, `request_resolution` | the learner via the app, or the agent for `source: claude` entries; `decision`, `reason`, `request_resolution` always by the agent; `request` always by the learner |
| `corrections/<id>` | `section`, `line`, `comment`, `status` (`open` · `done`), `created_at`, `resolution` | the app (learner); `status`, `resolution` by the agent |

Rules:

- One document per item and per inbox entry, so the learner and the agent
  never overwrite each other. The agent writes item and inbox documents with
  `merge` and only its own fields, never `set` on a document that exists.
- `decision` uses the values of §4 without the arrow; the reason of `parked:`
  and `unresolved:` goes into `reason` as well.
- Structural curriculum changes (add, drop, re-order, edit a milestone) go to
  `meta/proposal` and only take effect when the learner accepts them in the app.
  Status changes (`active` → `done`, next one → `active`) the agent writes to
  `meta/curriculum` directly, with a `revision` bump and a line in `changes`.
- Database rules: read and write `owner` only. The app is private to the learner.

## Versioning

This spec is `v0.6`. Breaking changes bump the minor version until 1.0 and
ship with a migration note. `scripts/validate.py` checks a repo against it.

**v0.1 → v0.2:** add `credentials` to `goal.md` (use `none` if unsure). New and
optional: `inbox.md`, `target_credentials`, milestone `credential`, item `part`,
`milestone: excursion`.

**v0.2 → v0.3:** no field changes; adds app storage (§8) as the default.

**v0.3 → v0.4:** optional `interests` in the goal; inbox `source`, `request`,
`request_resolution`; `## Suggested by Claude` in `inbox.md`.

**v0.4 → v0.5:** `meta/config.trigger_id` is no longer used; an existing value
may stay. The weekly scheduled task is found by the app link in its prompt.

**v0.5 → v0.6:** optional `fundamentals` and `tools` in the goal. Existing
goals stay valid; without them the curriculum stays as it is.
