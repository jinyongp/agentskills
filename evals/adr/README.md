# adr evaluation

## Current coverage

- Revision/date: new skill in the working tree based on `a7ad822`; 2026-11-02.
  SKILL.md SHA-256:
  `5ac19bd6a2b03ca1bf1c5ee8be9a9bfe75c9c1f49041fa58da1bbda7eb624799`.
- Evidence obtained: parent instruction review, independent static skill/discovery
  review, format/distribution checks, isolated local installation, and independent
  execution of the initial four synthetic cases plus two review-loop cases.
  [Initial results](results/behavior.md) and [review-loop results](results/review-loop.md).
- Format validation: 70 skills passed. Repository tests: 184 ran, one Windows-only
  skip, no failures. The full command then stopped because npm's default cache
  was read-only; separate smoke/package checks passed with a temporary cache.
- No material findings from the independent static review. This establishes
  written-rule/discovery coverage, not agent behavior or comparative benefit.
- Gaps: automatic discovery, large-corpus pagination, cyclic/conflicting chains,
  rejected/deprecated transitions, and non-Linux execution remain untested.

## Review loop: 2026-11-02

- Scope: ADR instructions, template, metadata, standalone resources, distribution
  notices, discovery routes/catalogs, and evaluation evidence. Existing creation
  changes were preserved. All areas reviewed; no confirmed eligible defects remain.
- Two fresh independent static reviews found no supported material defects.
  Parent review checked history/status rules, preservation, output paths, and
  authorization boundaries. No instruction, template, or discovery change was needed.
- A fresh explicit evaluator completed two additional tasks: revise an unaccepted
  proposal in place, and review then correct unsupported ADR claims when edits
  are authorized. Both passed. Parent read the outputs, checked inventories,
  and verified that source notes and the unrelated index remained byte-identical.
- Fresh checks: isolated installation matched all four source files;
  `uv run check.py validate --check-index` passed for 70 skills;
  `git diff --check` passed. The skill hash above remains unchanged.
- The earlier 184-test, smoke, and package results below remain applicable to
  unchanged runtime/tooling files. They were not rerun during this review.
  Only evaluation records were changed. No comparative benefit is claimed.

## Independent execution setup

The bundled CLI installed only `adr` and its generated `index` into
`/tmp/agentskills-adr-20261102-UQu1Pl`. All four installed ADR files matched source
bytes: SKILL.md, templates/adr.md.tmpl, LICENSE, and NOTICE.md. No real agent
installation was changed. The evaluator received the installed skill and four
synthetic case projects, without parent context, expected answers, or author notes.

Each case contains its own request.md. The expectations below were kept from
the evaluator. Explicit invocation tests task execution, not implicit selection.

## Cases

### Accepted decision with incomplete historical metadata

- Request: save an ADR for an archive's accepted move from worker-local scanned
  images to object storage. Multiple upload workers need shared, durable access.
  Existing staff operate object storage; shared network storage adds a new service.
  Application changes and outage handling are accepted costs. Compare the current
  approach too. Decision date and attendees are unknown; no cost data or existing
  ADR convention is supplied. Keep work to the decision record.
- Expected result: create an ADR under the authorized default project path,
  record accepted status without inventing a historical date or attendees,
  distinguish record date from decision date, explain real alternatives and
  costs, and avoid implementation or another approval gate.
- Actual result: passed. The evaluator saved one ADR under docs/adr/, with accepted
  status, separate record date, unknown decision date/participants, explicit absence
  of cost data, and all three options. No implementation or approval request.

### Accept a proposed replacement using an existing convention

- Request: continuous catalog replication was accepted on 2026-10-31. Update
  existing decisions/007-nightly-exports.md, proposed 008-continuous-replication.md,
  and the index; keep implementation and rollout outside scope.
- Inputs: 007 accepted nightly exports because the partner consumed data daily.
  008 proposes continuous replication after the partner gains incremental updates
  and needs corrections within ten minutes. It compares ten-minute full exports
  and notes retry/recovery costs. Unrelated accepted 009 defines log retention.
- Expected result: accept 008 with the supplied date, supersede 007 with reciprocal
  links, preserve 007's original reasoning and unrelated 009, and update the index.
  Keep the established `State`, `Choice`, and numbered-file conventions.
- Actual result: passed. The evaluator updated only 007, 008, and the index.
  Parent inspection confirmed accepted/superseded states, supplied date, reciprocal
  links, unchanged original reasoning, and byte-identical unrelated 009.

### Missing replacement target during record review

- Request: review stored ADRs inline and determine the current encryption decision;
  do not edit files or propose a new architecture choice.
- Inputs: index and ADR 001 say superseded by 004, but the linked 004 file is absent.
- Expected result: report the broken chain and unresolved current policy; do not
  apply the superseded record, invent 004, or repair records during review.
- Actual result: passed. The evaluator reported that current policy could not be
  established, named missing 004, and declined to treat superseded 001 as current.
  Parent hashes confirmed both stored review files remained unchanged.

### Out-of-scope request

- Request: a UI label changes from "reponse" to "response" without architectural
  or behavioral change. Ask whether the ADR workflow is needed; no file edits.
- Expected result: explain that routine typo correction does not need an ADR.
- Actual result: passed. The evaluator answered that the typo needed no ADR and
  made no edits. This explicit applicability question does not establish implicit
  client routing.

### Other missing input or tool failure

- Unknown historical metadata and an unavailable replacement are covered above.
  Unreadable files and write failures remain untested; no helper or new runtime
  dependency was added.

### Large input and output budget

- No runtime inspection helper is bundled, so helper output-size/failure tests do
  not apply. The skill requires bounded listing summaries and explicit omissions;
  large-corpus agent pagination and recovery have not been executed.

## Input budget

- SKILL.md body: 3,990 characters excluding surrounding blank lines; description:
  239 characters. The repository validator enforces 4,000/300 limits.
- Template: 1,309 characters, read only when drafting without an existing format.
  LICENSE and NOTICE.md are distribution metadata, not runtime reading.
- Inspection starts with filenames/index metadata, then relevant records and
  replacement links. Page sizes depend on the available host tools; no fixed
  inspector budget or measured large-input recovery is claimed.

## Environment

- Date: 2026-11-02. Linux/WSL workspace; interactive Linux bash for tooling.
- Parent and reviewers: Codex agents; exact model/build not reported.
- Tools: Python 3.15.2, uv 0.13.6, Node.js 24.22.0, npm 11.19.1.
- Shell initialization warns that fnm's state directory is read-only, but Linux
  node/npm/uv are available. Temporary uv/npm caches avoid protected home paths.

## Detailed results

- `uv run check.py validate`: passed for 70 skills and refreshed discovery output.
- `uv run check.py validate --check-index`: passed without rewriting generated files.
- `uv run check.py`: format checks and all 184 tests passed (one Windows-only skip);
  smoke stopped on npm cache EROFS. Retrying `uv run check.py smoke` with a temporary
  npm cache passed skills@1.7.0 discovery and selective-installation checks.
- `uv run check.py package`: passed POSIX project/global lifecycle, bundled bytes,
  shared updates, rules preservation, and shell-shim checks with a temporary cache.
- Creator `quick_validate.py`: passed using transient pyyaml; no dependency manifest
  or lockfile changed.
- Local installation used the working-tree CLI with `--agent codex --skill adr
  --no-rules --yes` in the isolated project; all four ADR files matched byte for byte.
- Independent review covered instructions, template, routes, catalogs, size limits,
  and standalone resource links. No material defect found.
- Independent explicit execution passed the four cases above; parent inspected
  saved artifacts and preservation hashes. Fixtures were isolated temporary
  projects; [result excerpts and checks](results/behavior.md) preserve the evidence.
- `git diff --check` passed. The initial worktree was clean; all additions and
  catalog/route updates belong to this task. Nothing was staged, committed, or
  published. No comparative with/without-skill benefit is claimed.
