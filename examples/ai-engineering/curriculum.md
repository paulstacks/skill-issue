---
revision: 1
milestones:
  - id: M1
    title: "How LLMs work"
    outcome: "Explain tokens, embeddings, attention and sampling without notes"
    check: "Explain-back to the agent, then a 10-question quiz"
    status: active
    est_weeks: 3
  - id: M2
    title: "Retrieval"
    outcome: "Build retrieval over own documents and measure its quality"
    check: "Working project with a recall measurement"
    requires: [M1]
    status: planned
    est_weeks: 3
  - id: M3
    title: "Evals"
    outcome: "Write an eval suite that catches regressions in an LLM app"
    check: "Eval suite run in CI on the M2 project"
    requires: [M2]
    status: planned
    est_weeks: 3
---

Fundamentals first: retrieval and evals only make sense once the model itself is understood.
