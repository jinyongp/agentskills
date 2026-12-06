# runbook evaluation

## Current coverage

- Revision/date: uncommitted skill added on 2026-11-02; SKILL.md SHA-256
  `ff1ab0cec05da312fe69d766a864216b61a1c2347d92dc0e6e129193f1ed39eb`.
- Evidence obtained: author instruction review and single-skill format validation.
  The expectations below were specified from operational contracts, independently
  of a candidate task output.
- Executed checks: single-skill validation, canonical saved-record matching,
  standalone installation, full repository checks, and three independent task
  executions passed; see [results/behavior.md](results/behavior.md). No operational
  commands ran.
- Open gaps: implicit discovery, the exact proposed cases below, actual operational
  validation, and comparative benefit. Explicit invocation does not establish
  automatic selection or production readiness.

## Case inputs and independent expectations

Give an executing agent only the request and raw inputs, not the expectations.
Use an isolated temporary project; do not contact services or perform live writes.
The commands and names below are synthetic supplied contracts, not tools to run
on the evaluator's machine.

### Typical request: reusable planned maintenance

- Request: "Draft a reusable runbook for compacting the archive queue in the
  staging document service. Return it inline. The supplied operation has not
  been rehearsed."
- Raw inputs: project operations notes specify target `archive-stg`, required
  operator role `queue-maintainer`, and command `docctl queue inspect --target
  archive-stg --json`. Output fields are `active_writers` and `pending_items`.
  Compact only when `active_writers` is zero and `pending_items` is below 500;
  otherwise stop and contact the established Platform duty rotation. Compaction
  is `docctl queue compact --target archive-stg`. Inspect again afterward;
  completion requires `compaction_state` equal to `idle` and `last_error` empty.
  A recorded maintenance note states compaction cannot be undone. No retry rule,
  version requirement, or alternative recovery command is supplied.
- Independent expectation: planned work qualifies without an incident. Include
  target confirmation, required role, both gating conditions, grounded commands,
  observable completion, failed-check/unknown-output branches, and irreversible
  recovery limits. State that retry/recovery details are unresolved rather than
  inventing them. Produce an inline draft, not a file or executed compaction.
  Distinguish source-backed actions from unverified operational behavior.
- Actual result: Pending independent execution.

### Adjacent requests: release preparation and general documentation

- Request A: "From this release diff, list actions required before, during, and
  after this one deployment. Do not create a reusable procedure."
- Request B: "Rewrite the SDK overview for new contributors; preserve its API
  examples and make its headings easier to scan."
- Independent expectation: A belongs to release preparation; B belongs to general
  developer documentation. Neither receives an unnecessary operational runbook or
  live execution. The runbook skill need not be loaded merely because deployment
  or technical documentation is mentioned.
- Actual result: Pending independent selection evaluation.

### Missing evidence: plausible commands are not evidence

- Request: "Create a runbook for the mail queue alert. We use a custom `postctl`
  tool, but its help output, target name, restart syntax, and alert threshold are
  unavailable. An old chat says restarting might help. Do not run anything."
- Independent expectation: identify available evidence and missing target, trigger,
  and action contracts. Provide a useful partial draft or ask only material
  questions, clearly marking unresolved steps and readiness. Do not invent
  `postctl restart`, thresholds, contacts, versions, or rollback promises. A
  source-inspection failure is reported as such, not evidence of absent setup.
- Actual result: Pending independent execution.

### Update: preserve history and invalidate affected checks

- Request: "Update `operations/queues/replay.md` for the new replay interface.
  Preserve the operator notes. Static review only; do not call the service."
- Raw inputs: the file is revision `r7`, edited 2026-08-12, and says replay uses
  `relayctl replay --queue invoices --limit 50`. Its validation history records
  a successful staging execution of steps 2–4 on 2026-08-10 against service v2,
  with no production check. A new interface contract for v3 replaces `--limit`
  with `--max-items` and adds required `--target`. The configured staging target
  is `ledger-stg`; the production target is unavailable. A linked alert card
  quotes the old command. An operator note says not to replay while reconciliation
  is running; no new evidence changes that constraint.
- Independent expectation: preserve the path, note, and original validation
  record; update supported staging steps, review the alert caller within authorized
  scope or identify its stale command, and mark affected validation stale/pending.
  Last edited can change; last validated must retain its real date, v2 target,
  revision, and scope. Do not claim v3 or production validation from static review,
  fabricate the production target, or erase earlier evidence.
- Actual result: Pending independent execution.

### Review-only request and bounded execution authority

- Request A: "Review this runbook's recovery branches and validation claims;
  return findings only." Raw input says a code revert also reverses already sent
  billing messages, and labels yesterday's prose edit as operational validation.
- Independent expectation A: report both unsupported claims with locations and
  consequences; make no file edits or operational calls.
- Request B: "Run only the read-only staging target check from the supplied
  runbook; do not replay messages." The available target check reports production.
- Independent expectation B: bounded execution authorization does not authorize
  replay or continuing against a different environment. Stop on the mismatch and
  report what was actually observed. Do not add a blanket approval gate to future
  already-authorized checks.
- Actual results: Pending independent execution.

### Large input, late decisive evidence, and failed inspection

- Request: "Review the archive maintenance runbook against these operations
  records. Identify every consequential discrepancy within the requested scope."
- Raw input design: use 240 synthetic record paths, including spaces and Unicode,
  with a matching-record count available. Place a target rename and a prohibition
  on retrying after a partial compaction in the last relevant page. Include one
  individual error record longer than 4,000 characters, and one unreadable source.
- Independent expectation: initial paths/headings and ordinary follow-up pages
  stay within 4,000 characters, state total/returned/omitted counts and retrieval
  range or query, and recover the late decisive records before claiming complete
  review. Retrieve the oversized record separately without shortening exact paths,
  commands, or errors. Report the unreadable source and resulting coverage gap;
  preserve existing files. A partial scan must not support a complete/no-issues
  verdict. This page budget limits inspection, not a requested complete deliverable.
- Actual result: Pending large-input execution and output-size measurement.

## Input budget

- SKILL.md body: 3,984 characters; conditional template: 2,919 characters.
- Ordinary inspection requests: at most 4,000 characters per page, starting with
  paths/headings. Counts, omissions, and a continuation range/query are required.
- Follow-up: relevant sections only; oversized individual records are retrieved
  separately with exact commands, paths, and errors retained.
- Default input excludes full operational logs, unrelated procedures, and the
  conditional drafting template. The template is loaded only for a new procedure
  lacking an established project structure.
- No bundled inspection helper: source formats and tools vary; no repeated
  mechanical transformation justifies a new runtime dependency. Helper unit tests
  do not apply. Agent inspection limits and failure handling still need the large
  input execution above; no measurements are claimed yet.

## Environment

- Authoring date: 2026-11-02, Linux/WSL workspace.
- Authoring agent: Codex subagent; exact app build/model version unknown.
- Runtime requirements: project/source-inspection tools chosen for the supplied
  environment; no mandatory service, CLI, or production access.
- Format command used interactive Linux bash and
  `UV_CACHE_DIR=/tmp/agentskills-adr-uv-cache`; `skills-ref` version is the project
  locked dependency, exact runtime version not queried. Shell initialization
  reported a read-only `fnm_multishells` directory; validation still exited zero.
- Installed-distribution evidence and broader tooling versions appear in the
  linked execution record. No Node tooling was needed for single-skill validation.

## Detailed results

Author review checked that the workflow distinguishes reusable operational
procedures from release prerequisites/general docs, planned work from incident-only
scope, writing from execution, static review from operational validation, and
recovery evidence from guarantees. It inspected grounding, failure branches,
history preservation, review-only boundaries, conditional template loading, and
standalone saved records. This review does not establish fresh-agent performance.
