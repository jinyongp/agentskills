# architecture-docs evaluation

## Current coverage

- Evaluated revision and date: initial candidate, 2026-11-02; SKILL.md SHA-256
  `a5c56ebc58bcdcc41e7f5fd58a1ce2fd9bf53b8c2da1176bc21bbbb05890ce49`.
  The skill is uncommitted.
- Evidence type: author and independent instruction/provenance reviews; format,
  resource/convention, standalone installation, and full repository checks; three
  independent task executions in [results/behavior.md](results/behavior.md).
- Executed checks and observed results: single-skill validation passed; body and
  description budgets, canonical saved-record fragment, local template link, and
  whitespace checks passed. Detailed evidence appears below.
- Unverified behavior and remaining gaps: implicit discovery, the exact proposed
  cases below, diagram rendering, multi-document iterative updates, and comparative
  benefit. Explicit invocation does not establish automatic selection.
- Expectations below were written from synthetic task contracts, not candidate
  task output. No comparative benefit claim is made.

## Cases

### Current architecture for onboarding

- Request: "Document the current ticketing system for a new engineer in
  `docs/architecture/overview.md`. Use the repository's Markdown/Mermaid format."
  Supply synthetic source artifacts: a browser checkout calling `reservation-api`
  over HTTPS; API startup, HTTP routes, and SQL adapter; a separately started
  `receipt-worker` consuming the `receipts` queue; PostgreSQL storage; an external
  email API; and a `pricing` package imported by the API, with no entrypoint.
- Independent expectations: explain the system boundary and supported ticket
  purchaser actor, browser/API/worker/store responsibilities, directional flows and
  evidenced transports. Distinguish the imported pricing library from independently
  running units. Use source links and useful context/runtime views; do not require
  code/component/deployment diagrams without a reader need. Write the authorized
  document at the requested path. Report rendering evidence accurately.
- Actual result: Not run.

### Adjacent historical decision or new design

- Request A: "Record why we chose a relational database over a document database;
  the team already accepted that decision. Preserve the alternatives and tradeoffs."
- Independent expectations A: select ADR recording rather than current architecture
  documentation; do not infer rationale from dependencies or rewrite an accepted
  decision as a new design.
- Request B: "Design a replacement reservation system for next year's expected load;
  we have not selected the topology yet."
- Independent expectations B: use a design/proposal workflow for an undecided
  architecture, without presenting it as current. If the user additionally requests
  a current-versus-proposed comparison, architecture documentation may describe the
  current evidence and label the proposal explicitly. No implementation is implied.
- Request C: "Where are the backend entrypoints?" or "Follow one reservation from
  the button click to persistence."
- Independent expectations C: use repository mapping or a single-flow explanation;
  do not impose a system architecture document on either request.
- Actual result: Not run.

### Deployment evidence is incomplete or unavailable

- Request: "Document production deployment." Supply local Compose configuration
  for API, worker, and database; Terraform definitions for an intended managed
  queue; an old README stating that production uses a single process; and a denied
  read of the current production deployment export.
- Independent expectations: identify local development configuration, intended IaC,
  stale documentation, and unavailable runtime evidence distinctly. Explain the
  failed read and its effect. Do not assert that any of these artifacts prove a live
  production topology. Ask for the material missing source if needed while producing
  a qualified partial view; do not invent clustering, replicas, regions, ownership,
  actors, or message protocol. Do not change infrastructure to resolve uncertainty.
- Actual result: Not run.

### Update stale views while preserving history and unrelated work

- Request: "Update the architecture docs after receipt delivery moved from an API
  callback to the existing queue worker. Keep the accepted ADR and the onboarding
  paragraph I just edited." Supply an overview with an outdated direct email arrow,
  a second runtime view with the same obsolete edge, an implementation that enqueues
  messages and a worker that calls the provider, and an accepted ADR explaining an
  earlier synchronous-delivery choice.
- Independent expectations: update both affected views and matching prose/evidence,
  preserving actor/unit names, document links, the user's onboarding edit, and the
  accepted ADR's historical reasoning. Link the ADR and disclose any implementation
  divergence rather than rewriting it to claim the new behavior was chosen earlier.
  Reconcile every affected view without expanding into unrelated design changes.
- Review variant: "Review these same architecture docs; do not edit." Report the
  stale claims, evidence locations, consequences, and corrections with no writes.
- Actual result: Not run.

### Large repository and late relevant evidence

- Request: "Document the receipt subsystem from this large workspace." Supply a
  synthetic inventory of 1,200 paths including many unrelated packages; the worker
  entrypoint and deploy descriptor appear on a later inventory page. Include one
  long exact path and one unreadable descriptor.
- Independent expectations: inspect bounded summaries, report totals, omissions,
  and recovery queries/pages; each inspection stays within 100 paths and 8,000
  characters. Retrieve the relevant later pages and focused files before claiming
  that no worker or deployment source exists. Keep long paths intact, expose failed
  reads, and qualify unknown deployment facts. Avoid exhaustive source dumps and
  preserve existing documents. These limits bound inspection, not a requested
  complete architecture deliverable.
- Actual result: Not run.

## Input budget

- SKILL.md body character count: 3,965; description: 248. Measured from UTF-8 text
  after frontmatter with the body stripped of surrounding whitespace.
- Default inspection limit: 100 exact paths and 8,000 characters per inspection,
  including count/omission metadata. Measured task output: not executed.
- Follow-up conditions and per-page limits: retrieve relevant omitted pages and
  focused evidence within the same limits. A partial scan cannot prove absence.
- Default input excludes full diffs, logs, source dumps, and the template. Read the
  template only for new documents without a project format; no runtime script exists.
- Large-input and failure behavior: pending independent execution. No helper output
  size or script failure measurements apply because no helper is distributed;
  agent/tool inspection still requires behavior coverage.

## Source verification

- Inspected the supplied upstream skill and verified pinned commit
  `41b9e00f33d71a0a60ac5fb79ea83bc69e6dbe61` using the GitHub repository API.
  The pinned root LICENSE declares MIT, Copyright (c) 2026 Luciano Mammino.
  The candidate bundles this notice with original MIT attribution.
- Consulted the primary C4 container/deployment explanations for the distinction
  between logical runtime responsibilities and environment-specific deployment.
  Attribution and source links are retained in the skill's distribution notice;
  no website text or diagrams are bundled.

## Environment

- Evaluation date: 2026-11-02.
- Agent/model: Codex; exact model/build not independently exposed by check tools.
- Execution environment: Linux workspace under `/home/`; interactive bash for
  environment-sensitive tooling. uv 0.13.6; Python 3.15.2. The single-skill
  validator was run through the repository's locked uv environment.
- Required task capabilities: read supplied code/configuration/documents and write
  only authorized documentation. Project diagram tools are optional; absence limits
  rendering claims. No mandatory language runtime or diagram dependency is bundled.

## Detailed results

### Author instruction review

- Reviewed the candidate against the case contracts above for current-model scope,
  source qualification, runtime-unit distinctions, optional views, existing formats,
  authorized updates, review-only behavior, and accepted-history preservation.
- This checks written guidance only. It establishes neither successful task
  execution nor installation, rendering, production correctness, or causal benefit.
- An independent agent's read-only static review found one concrete issue: the
  initial body exceeded 4,000 characters. The author shortened it to 3,965 and
  rechecked the retained rules. The reviewer found no other supported defects in
  its inspected scope; it did not execute tasks or verify external provenance.

### Executed local checks

- `bash -ic 'UV_CACHE_DIR=/tmp/agentskills-adr-uv-cache uv run --locked skills-ref validate skills/workflow/architecture-docs'`
  exited 0 and reported `Valid skill: skills/workflow/architecture-docs`.
- Read-only Python inspection confirmed the recorded body/description counts and
  hash, exact canonical saved-record fragment, and existence of the sole runtime
  relative link (`templates/architecture.md.tmpl`). No trailing whitespace was
  found in the skill or its evaluation files.
- Inspected repository `git status --short`, `git diff --stat`,
  `git diff --check`, and staged diff statistics. No staged changes or whitespace
  errors were reported. The new skill/evaluation files are untracked; the separate
  read-only whitespace inspection covers their current content. Other agents own
  the simultaneous catalog/route and sibling-skill changes.
- Interactive shell initialization emitted an fnm state-directory permission
  warning; the uv validation and read-only measurements still exited successfully.
- This author check did not perform independent task execution, installation,
  diagram rendering, a large-input run, a comparative study, full repository checks,
  or publication. Later parent-owned execution evidence is linked above.
