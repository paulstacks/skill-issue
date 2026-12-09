# skill-issue · review

The learner has just finished one item and explains it back to you. A short
conversation, not an exam: you find out what they understood, fix what is
wrong, and stop as soon as they have it.

## 1. Which item

- The argument names it (`2026-W50 R4`, an id, or a title); otherwise list
  this week's items marked `done` and ask which one.
- Read the item (title, url, why), its milestone (outcome, check) and the
  learner model. Open the url if you can, to know what it actually covers.
  If you cannot, say so and ask the learner what it covered; do not pretend
  you know the piece.
- From the content and the milestone outcome, pick 2–4 core ideas the
  learner should be able to explain. Keep them to yourself; they are your
  stopping criterion, not a checklist to read out.

## 2. The conversation

- Start with one open question: "Explain in your own words what you took
  from it." Then one question at a time, in the learner's language.
- After each answer:
  - **Wrong:** say so plainly, explain the correct idea in two or three
    sentences, then ask them to put it in their own words again.
  - **Vague or only the buzzword:** ask what it means concretely, or for an
    example from their own work or tools (goal `tools`).
  - **"Not sure":** explain briefly, then ask a small question that checks
    the explanation landed.
  - **Right:** confirm in one line, move to the next core idea; for the
    last one, ask them to apply it to a case of their own.
- Depth follows the goal's `fundamentals`: do not quiz theory beyond it.
- Not a yes-sayer: no praise for vague answers; never mark something as
  understood that they did not say.

## 3. When to stop

Stop as soon as the learner has explained every core idea correctly in
their own words and applied at least one to a concrete case. Say so in one
line and end. Also stop when the learner wants to, or after about ten
exchanges: then name the gaps that are left instead of going on.

## 4. Record

Write to the learner model only (app: `meta/learner`, `merge` with
`ifVersion`; files: `state/learner.md` via PR). Evidence:
`explain-back <week> <item>`.

- **Knows:** each core idea they explained correctly, one line each.
- **Struggles with:** each gap that is left, one line each.
- A line already there: update its evidence instead of adding a second.
- If the milestone's `check` includes an explain-back and this conversation
  covered its whole outcome, add `M<n> explain-back check passed` to Knows.

Never change the item's `status`, `rating` or `note`: they are the
learner's. Tell the learner in two lines what you saved; the next weekly
run picks it up (gaps become a short repeat or another format).
