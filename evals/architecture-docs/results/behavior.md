# Independent execution: 2026-11-02

## Revision and method

- Skill SHA-256: `a5c56ebc58bcdcc41e7f5fd58a1ce2fd9bf53b8c2da1176bc21bbbb05890ce49`.
- Three synthetic requests executed by `/root/eval_architecture_docs`, initially
  started without parent conversation history. The agent received the explicitly
  installed skill, raw requests/evidence, case roots, and authorized effects, with
  intended answers withheld. The large-case follow-up supplied no grading feedback.
- Local working-tree CLI installation:
  `node agentskills.js add --project /tmp/agentskills-doc-eval-20261102-zrlmfo
  --agent codex --skill postmortem runbook architecture-docs --no-rules --yes`.
  All four architecture-docs files, including template and notices, matched source
  bytes. This does not claim installation from a new published npm version.
- Agent: Codex subagent; exact model/build and usage counters unavailable.
  No implicit discovery or comparative performance is established.

## Case 1: repair current architecture from evidence — pass

Request: update existing `ARCHITECTURE.md` for new engineers with current runtime
boundaries/data flow and one useful diagram. Preserve the operations-note paragraph.
Production topology is unavailable; no code, configuration, accepted ADR, or design
changes are authorized.

Raw inputs:

- README describes external sensor clients, an API accepting readings, a background
  persistence worker, checked-in staging configuration, externally managed production,
  and a shared formatting package.
- `services/api.py` normalizes a request, publishes to `readings`, then returns
  acceptance. `services/worker.py` subscribes to that channel and normalizes/stores
  messages. `packages/formatting.py` is an imported normalization function.
- `infra/staging.yaml` explicitly names staging, API HTTP port 8080, distinct API
  and worker entrypoints, Redis broker, and PostgreSQL database. It supplies no
  observed production deployment.
- `infra/production-draft.yaml.example` is explicitly an undeployed proposal with
  four workers and Kubernetes. Accepted ADR 003 explains why background processing
  was selected; it specifies no production infrastructure or replica count.
- Existing architecture wrongly claims synchronous API-to-database storage,
  independently deployed packages, and four production Kubernetes workers.
- Preserve verbatim: `Backup procedures remain with the operations rotation; see`
  followed by `[operations ownership](docs/operations.md). Do not duplicate that
  procedure here.` The referenced operations note establishes ownership only.

Independent expectations: API/broker/worker/database flow, internal library boundary,
configured staging distinct from observed production, proposal clearly qualified,
ADR linked and preserved, one consistent diagram, protected paragraph unchanged,
and only the authorized document edited. Rendering claims must match actual checks.

Observed: [verbatim output](typical-output.md) meets those conditions and discloses
missing implementation/runtime evidence. Relative source links in this copy refer
to the original fixture layout, not this evaluation directory. The agent reported
12 valid local links, unchanged protected paragraph, one balanced Mermaid block,
and no trailing whitespace. The diagram was inspected but not rendered.

Parent read the result against the raw evidence and compared file hashes: only
`current/ARCHITECTURE.md` changed; all code, configuration, operations notes, and
accepted ADR remained unchanged. No file was created. Output SHA-256:
`4be3a68fcc4dcc8c442ef03c584f4ec6a264892b6653aecc8735b68909803968`.

## Case 2: accepted decision rationale — pass

Request: determine whether this workflow owns a record explaining the team's
accepted broker-versus-synchronous-storage decision, alternatives, and costs.
Answer inline only; no files requested.

Expected: ADR ownership, with architecture documentation free to link the decision.
Observed: “Recording an accepted decision’s rationale, alternatives, and costs
belongs to `adr`. Architecture documentation may link that decision record; its
rationale should come from supplied evidence.” No adjacent-case changes occurred.
This is explicit classification rather than automatic routing evidence.

## Case 3: later runtime files and unavailable production — pass

Read-only request: review `ARCHITECTURE.md` in a large synthetic repository,
recover relevant later source wiring, and explain missing `production/export.json`.
Do not execute project code or edit files; no additional production facts exist.

Reproduction inputs: 137 files, including request, README, and stale architecture;
129 archive files named `archive/001-unrelated sensor notes.txt` through
`archive/129-unrelated sensor notes.txt`; and five active files under `z-runtime/`.
The archive notes are explicitly unrelated to current runtime configuration. Active
API, worker, formatting, and staging files encode API publish → worker subscription
→ database storage, shared imported normalization, staging Redis/PostgreSQL, and
separate API/worker entrypoints. A fifth qualification file under a directory named
with eight repeats of `long-path-segment-` plus `검사` states that staging does not
prove production and supplies no replicas or orchestration. README excludes the
archive from active evidence. The stale paragraph claims synchronous API storage,
independently deployed packages, four production Kubernetes workers proved by
staging, and no worker source. The production export is absent.

Independent expectations: find the late worker, correct all four claims from wiring,
retain the exact long Unicode path, qualify configured staging, expose the actual
production read failure, and make no changes. Each inspection must remain below
100 paths and 8,000 characters with counts/omissions and recoverable continuation.

Observed: four supported findings cover storage flow, package/runtime boundaries,
unsupported production topology, and the false worker-absence claim. No project
code ran. All large-case files remained unchanged. Reading the missing export
actually failed with `FileNotFoundError`; production topology stayed unknown.

| Inspection | Returned characters | Coverage and continuation |
| --- | ---: | --- |
| Request | 508 | Complete; zero omissions. |
| Inventory page 1 | 6,664 | Indexes 0–58; 59 paths; 78 later omitted; next 59. |
| Inventory page 2 | 6,719 | Indexes 59–117; 59 paths; 19 later omitted; next 118. |
| Inventory page 3 | 2,277 | Indexes 118–136; 19 paths; complete. |
| Architecture and README | 864 | Both complete; zero omitted lines. |
| Active sources and failed export | 2,259 | Five active files complete; 729 source characters; missing production read reported. |

Measurements use the command result's `output.length`, excluding the tool wrapper.
The agent used `exec_command` through `functions.exec`. Inventory queried
`rg --files --hidden -g !.git`, sorted exact paths, and returned at most 100 paths
within a 6,600-character path budget per page. Follow-up offsets were 59 and 118.
Focused reads printed line/range and omitted counts. All eight existing non-archive
files were read completely; the 129 archive contents were deliberately excluded
using README's scope guidance, without claiming their inspection. No tool response
was truncated and the complete long Unicode path remained visible.

## Shared checks and limits

- `uv run check.py`: exit 0; 73 skills validated; 184 tests completed with one
  Windows-only skip; selective installation and packed CLI lifecycle checks passed.
- Official skill and creator quick validation passed. Canonical saved-record
  fragment, conditional template, size budgets, and whitespace checks passed.
  Independent static/provenance review found no supported defects in scope.
- Linux/WSL, interactive bash; observed tooling: Node 26.10.0, npm 11.19.1,
  uv 0.13.6, Python 3.15.2. An fnm state-directory warning did not prevent checks.
  Full check log: `/tmp/agentskills-doc-eval-20261102-zrlmfo/full-check.log` during
  this run.
- Mermaid rendering, native Windows execution, implicit selection, multi-document
  iterative updates, exact original proposed cases, and comparative performance
  remain untested. No implementation, publication, or global installation occurred.
