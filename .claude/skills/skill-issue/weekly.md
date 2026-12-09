# skill-issue · weekly

You plan one week for one learner. You usually run unattended: never stop to
ask; decide, and explain the decision where the learner will read it (the
week's `changes`, the PR body in files mode).

## 0. Preconditions — stop early, cheaply

1. Find the store (SKILL.md, Storage). None → stop, point to `/skill-issue onboard`.
2. Target week: the argument if given, else the current ISO week
   (`date -u +%G-W%V`, or compute it).
3. Stop with one line, changing nothing, if:
   - the curriculum has revision 0 or no milestones;
   - the target week already exists (app: `weeks/<target>`; files:
     `weeks/<target>.md`, or an open PR `skill-issue: week <target>`).
4. App store: compare `meta/config.app_version` with the `skill-issue-app`
   meta tag in `assets/app.html`. If the bundled app is newer, republish the
   page from that file onto the learner's artifact (keep its title) and update
   `app_version`. The database is untouched by this.

## 1. Read

- Goal, curriculum, pending proposal (app), config, learner model, sources.
- The last three weeks with all items.
- Inbox entries, and open corrections (app).
- The `Watching:` line of the last week's `changes` (Radar).
- Feedback on the plan: app → each week's `review`; files in a git repo →
  state and comments of the last three PRs titled `skill-issue:` (via `gh`
  if available; otherwise continue without and say so).
- A proposal the learner `rejected` since the last run: do not propose the
  same change again unless new evidence supports it.

## 2. Evaluate last week

- Per item: done / skipped / todo, rating, note, and `explain-back` lines in
  the learner model (review mode). A gap left there: plan a short repeat or
  the same idea in another format.
- A rejected plan (`review.state: rejected`, or a closed unmerged PR): find
  out why from the comment and do not repeat the pattern.
- Unfinished `todo` items: carry at most two over, only if still the best next
  step; reuse the URL, new item id, `why` says "carried over".
- Ratings 1–2 or notes like "too long / too hard / boring": change format,
  length or level, and record the lesson in the learner model.

## 3. Update the learner model

- Add, correct or remove lines in the four sections; every line has evidence
  such as `2026-W50 R2, rated 2, "too abstract"` or `review 2026-W50`.
- Open corrections from the learner: fix or remove the line they point to,
  then set the correction `status: done` with a one-line `resolution`.
- Doubts go to open questions. Do not add a line that is already there (an
  earlier run may have stopped after this step).

## 4. Curriculum

- Set a milestone `done` only when feedback shows its `check` passed. Then
  activate the next one whose `requires` are all done. Write these status
  changes directly, bump `revision`, mention them in `changes`.
- Structural changes (add, drop, re-order, edit): app → write
  `meta/proposal` (`status: pending`, full new milestone list, `reason`
  citing evidence, `revision` = current + 1); the learner decides in the app.
  Files → change `curriculum.md` in the PR. Never delete or reuse ids.

## 5. Inbox

- Triage new entries (no decision yet) with the rules of onboard.md §2, using
  `credentials` and `interests` from the goal.
- Entries the learner wants reconsidered (app: `request: include`; files: the
  decision was deleted): decide again, preferring to include it. Write the new
  `decision` and `reason`, and in the app `request_resolution` (one line).
- Interests: when the inbox has no fitting excursion, search for one in the
  learner's `interests` and add it as a `source: claude` entry first.
- Entries scheduled in a week whose item is now `done` (last part, if split)
  → `done`.
- Never change the learner's text of an entry.

## 6. Pick this week's items

Budget: `weekly_minutes`. Items: at most `max_items`.

1. Serve the `active` milestone(s); at most one item may prepare the next
   `planned` one.
2. **Inbox first.** Entries assigned to an active milestone, and a course in
   progress (`part` not finished), go before web results when they fit. Mark
   them scheduled (`<target> R<n>`).
3. **Long courses** (more than about half the budget): split into parts,
   `part: n/m`, one coherent unit per week (module, chapter, lesson range)
   named in the title.
4. Split the budget by `formats` weights; never drop a format with weight
   ≥ 0.2 for the week.
5. Fill the rest from the web. Rank candidates in this order:
   1. Source type: primary (papers, specs, official docs and courses, the
      author's own talk) before practitioners' write-ups before aggregators;
      listicles and "X changes everything" pieces never.
   2. Author: a track record in the field, shown by the page or a search.
   3. Level fit for this learner.
   4. Age fit: tools and APIs from the last ~6 months (older ones only if the
      page shows they are current); fundamentals may be old.
   5. The learner's ratings in sources: prefer hosts and authors they rated
      4–5, avoid those rated 1–2.
   6. Tools: for practice, prefer material on the tools in the goal's
      `tools` over other tools that teach the same.
   7. Popularity (views, stars) only to break a tie, never as a reason.
   Theory beyond the goal's `fundamentals` level: leave out.
   New topics only through the Radar below.
6. Filters: not already in sources (same URL) except carry-overs and the next
   part; matches `languages`; respects `free_only` and `avoid`; fits the level.
7. URLs only from search results, fetched pages or the inbox. Fetch each
   chosen URL; drop it if the site answers with an error, or the page is not
   what the title says. If your environment's network refuses the host (the
   request never reached the site), keep the URL only when it came from a
   search result or the inbox, and end its `why` with "Link not checked"
   (in the stored language). Never keep an unchecked URL from anywhere else.
8. `minutes`: realistic for this learner (pauses, notes, exercises), sum ≤
   budget + 10 %.
9. `do` items: a concrete task with a done-criterion that feeds the
   milestone's `check`.
10. Certificates: exam preparation and the exam itself only for a milestone's
    `credential`, as `do` items in its last weeks.

### Excursion — at most one, only when it fits

Consider one inbox entry marked `excursion`. Offer it only if at least one is
true, and say which in `why`: it connects to this week's items; the learner
finished last week with room to spare; their notes asked for something lighter
or broader. Otherwise none. `milestone: excursion`, ≤ 45 minutes, `why` starts
with "Optional.", not counted in the budget. Never the same skipped excursion
two weeks in a row.

### Radar — new topics

At most three searches per run for what is new around the active
milestone, the goal's `outcome` and the tools in `tools` (new specs, tools,
methods, major releases). A topic may
enter the plan only if all five hold; say which evidence in `why`:

1. **Concrete:** one sentence says what it lets you do that you could not
   before, backed by a primary source (spec, official docs, paper).
2. **Confirmed:** at least two credible sources not from its maker.
3. **Adopted:** several vendors support it, or real use is shown.
4. **Settled:** public for about 8 weeks or more.
5. **Relevant:** it moves the active milestone or the outcome forward.

Passing topics: one item at most this week; a new milestone only as a
proposal (§4). Failing but plausible topics: end `changes` with
`Watching: <topic> (missing: <test numbers>)`, at most three; re-check them
next run. Buzzwords that fail test 1: leave out.

## 7. Write the week

Fields per FORMAT.md §3: `generated_by` = `<runner from config>/<your model id>`,
`curriculum_revision` after step 4, `changes` = one paragraph on what changed
vs. last week and why, citing feedback, plus the Radar's `Watching:` line. Learner fields start as `todo`,
empty rating, empty note. Order items in the sequence to do them.

- **App**, in this order, so that an existing week means a complete run
  (§0.3): inbox decisions and corrections (`merge`, with `ifVersion`); learner
  model; curriculum or proposal; then one `db_write` creating `weeks/<target>`
  and every `weeks/<target>/items/R<n>` (`set`, with `order`); last
  `meta/sources`: make sure every item of every week document is in it (add
  missing ones, refresh status and rating), so a failed write heals next run.
- **Files:** write `weeks/<target>.md` and the changed files, run
  `scripts/sync_sources.py` and `scripts/validate.py`. In a git repo: commit
  on a new branch (or the branch your environment designates), push, open a
  PR titled `skill-issue: week <target>` whose body lists the items (title,
  format, minutes, why), the changes, what you learned about the learner,
  inbox decisions, and how to give feedback. If push or PR fails, say so.

## 8. Report

One short message: link to the app (or PR), planned minutes, the one change
that matters most, anything that failed, and any link marked "Link not
checked" with its host.
