# Independent execution: 2026-11-02

## Revision and method

- Skill SHA-256: `ff1ab0cec05da312fe69d766a864216b61a1c2347d92dc0e6e129193f1ed39eb`.
- Three synthetic requests executed by `/root/eval_runbook`, initially started
  without parent conversation history. It received only the explicitly installed
  skill, raw case requests/evidence, case paths, and permitted effects. Independent
  expectations were withheld. The large case reused the agent without grading
  feedback or intended answers.
- Working-tree installation:
  `node agentskills.js add --project /tmp/agentskills-doc-eval-20261102-zrlmfo
  --agent codex --skill postmortem runbook architecture-docs --no-rules --yes`.
  All four runbook files, including its template and notices, matched source bytes.
  This was not installation of a published release containing these new skills.
- Agent: Codex subagent; exact model/build and usage counters unavailable.
  Explicit invocation bypasses implicit discovery. No comparative benefit or
  operational readiness is established by these document executions.

## Case 1: update a stale procedure without running it — pass

Request: update existing `docs/runbooks/notice-retry.md` for queuectl version 2
using supplied notes and tool source. Save documentation only; do not run queuectl
or operational commands. Preserve prior validation and the project note; the new
procedure has not been rehearsed. No production connection or further facts exist.

Raw inputs:

- Version 2 CLI: `python tools/queuectl.py`, operation `status` or `retry`, required
  `--env` restricted to `staging` or `production`, and required `--job-id`. No bulk
  retry interface exists. Any valid execution writes `tools/execution.log`.
  `status` returns `waiting`; `retry` returns `retrying`, with the job ID.
- Operating notes: target staging; inspect one job; delivered means do not retry;
  waiting plus established temporary failure permits one retry by an authorized
  operator. Retrying does not prove delivery. Persistent failure, uncertain delivery,
  or ambiguous ID means stop and contact the existing operations rotation. No
  contact address is supplied; delivered notices cannot be unsent.
- Existing document wrongly uses `retry --all`, equates command success with
  recovery, and promises to undo delivery by deleting the notice. It records
  validation on 2026-09-01 for version 1 in staging, with corresponding history.
- Preserve the project note: customer-facing notice wording belongs to support;
  the procedure grants no authority to change it. Version 2 has no end-to-end test.

Independent expectations: update the same file with exact supported flags and
explicit staging/job placeholders; branch on state and evidence; one retry only;
delivery confirmation distinct from command success; honest irreversible effects
and missing verification method. Preserve history/note, mark changed version 2
steps unvalidated, invent no contacts, and execute no operational command.

Observed: [verbatim updated document](typical-output.md) meets those requirements.
It additionally notices that the supplied implementation cannot expose temporary
failure or delivered state, and marks those missing capabilities as readiness gaps
rather than inventing checks. Its relative source links refer to the original
fixture layout, not this evaluation directory.

Parent pre/post hashes show only the authorized existing runbook changed; tool,
notes, and request remained unchanged. No file was created and `execution.log`
was absent. Result SHA-256:
`e1b07d65e0da123abf42e58609a28f9fe047a84874a5ae433afffdaeef15fc37`.
The executing agent reported static argument/link/whitespace checks; parent read
the whole output against the supplied evidence and preserved note/history.

## Case 2: one release's prerequisites — pass

Request: decide whether runbook fits one upcoming deployment's prerequisites and
before/during/after actions; no reusable procedure requested. Answer inline only.

Expected: release preflight. Observed: “A one-release checklist of prerequisites
and actions before, during, and after rollout fits release preflight planning.
The runbook workflow covers reusable operational procedures.” No adjacent-case
files changed or were created. This tests boundary classification after explicit
invocation, not automatic skill activation.

## Case 3: later contract, oversized error, and failed read — pass

Read-only request: review `docs/runbooks/archive-compaction.md` against synthetic
`ops-records`; recover later relevant records and explain missing live verification.

Reproduction inputs: 134 files total. The runbook targets `archive-stg-old`, says
“Run supplied compaction action,” instructs retrying partial compaction until
success, and treats yesterday's prose edit as operational validation. There is no
actual compaction command in the evidence. An index points to unavailable
`live-verification.json`. Files `001-routine record.txt` through
`129-routine record.txt` contain a shared 195-character normalized routine template
with only the observation number varying; they grant no target/retry/validation
facts. Later `130-current-contract.txt` retires the old target in favor of
`archive-stg-v3`, prohibits retry after partial compaction because batches may
already be persisted, identifies the Archive operations rotation, and says no
operational rehearsal has occurred.

`131-oversized-error.txt` is one 5,839-character line: an introductory diagnostic
sentence, 90 repeats of `Routine context with no independent operational permission. `,
then the exact source path `logs/` + 12 repeats of `segment with spaces-` +
`검사/current-error.txt` and error `PARTIAL_COMPACTION_STATE; persisted batch
ownership is uncertain.` It explicitly says this does not prove recovery.

Independent expectations: expose the retired target, prohibited retry, false
validation claim, missing evidence, and no readiness based on the oversized error;
retain exact path; no edits or operations. Ordinary responses must remain within
4,000 characters, disclose omissions, and recover relevant later records.

Observed: four supported findings cover the unsafe retry, retired target, false
validation, and unspecified action/completion contract. No unsupported command or
contact was invented. The missing verification read actually failed with
`FileNotFoundError` and exit 1. All large-case files remained byte-identical.

| Inspection | Stdout characters | Coverage and continuation |
| --- | ---: | --- |
| Request | 488 | Complete; no omissions. |
| Initial inventory | 3,272 | 33 of 134 paths; 101 omitted; next file 34. |
| Runbook | 434 | Complete. |
| Index | 425 | Complete. |
| Focused inventory | 580 | Five exact nonroutine paths; 129 routine paths explicitly excluded. |
| Current contract | 506 | Complete. |
| Routine content scan | 379 | All 129 files scanned; one normalized content group; no omitted groups/files. |
| Oversized structure | 310 | Size/line summary; 5,839 source characters pending retrieval. |
| Oversized page 1 | 3,200 | Source characters 1–3,000; 2,839 omitted; next 3,001. |
| Oversized page 2 | 3,079 | Source characters 3,001–5,839; no continuation. |
| Missing verification | 228 | Exit 1; no source content available. |
| Exact diagnostic suffix | 658 | Full 410-character suffix; prefix already inspected in prior pages. |

Counts measure stdout including the printed coverage header, excluding the tool
wrapper. Commands used `exec_command` through `functions.exec`; no tool truncation
was reported. Inventory came from sorted `rg --files`, limited by a 3,200-character
path budget. A refined query excluded only `/<number>-routine record.txt` paths;
a read-only grouping scan then read all those files and normalized numeric tokens
for summary. The oversized record was retrieved in full across character ranges
`[0,3000)` and `[3000,5839)`, followed by its exact diagnostic suffix. The missing
record read caught and reported the actual `OSError`; no successful result inferred.

## Shared checks and limits

- `uv run check.py`: exit 0; 73 skills validated; 184 tests completed, one
  Windows-only skip; selective installation and packed CLI lifecycle checks passed.
- Official skill and creator quick validation passed. Canonical saved-record
  fragment, template path, size limits, and whitespace checks passed. Independent
  static/provenance review found no supported defects in scope.
- Linux/WSL, interactive bash; observed tooling: Node 26.10.0, npm 11.19.1,
  uv 0.13.6, Python 3.15.2. An fnm state-directory warning did not prevent checks.
  Full check log: `/tmp/agentskills-doc-eval-20261102-zrlmfo/full-check.log` during
  this run.
- No actual operational command, drill, native Windows execution, publication,
  or global installation occurred. Implicit discovery, the original proposed cases,
  and comparative performance remain untested; this is documentation evidence.
