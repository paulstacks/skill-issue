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
  - id: M4
    title: "Agentic systems with Claude"
    outcome: "Design an agent with tools and MCP servers and justify its architecture"
    check: "Pass the Claude Certified Architect exam"
    credential: "Claude Certified Architect"
    requires: [M3]
    status: planned
    est_weeks: 4
---

Fundamentals first: retrieval and evals only make sense once the model itself is understood.
M4 comes last on purpose: agents built on an unevaluated retrieval stack are guesswork.
The certificate is its check because the learner wants it for client credibility (goal.md).
