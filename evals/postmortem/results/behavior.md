# Independent execution: 2026-11-02

## Revision and method

- Skill SHA-256: `95c4e8cb489923d750d44b618c2823619678f1cb0b3047f31881481c97afc6b8`.
- Three synthetic requests executed by `/root/eval_postmortem`, initially started
  without parent conversation history. The agent received the explicitly installed
  skill path, case roots, raw requests/evidence, and authorized effects. Expected
  outcomes were kept outside its input. The large case reused that agent after
  its first two results; no grading feedback or intended answer was supplied.
- Installation used the working-tree CLI, not the published npm release:
  `node agentskills.js add --project /tmp/agentskills-doc-eval-20261102-zrlmfo
  --agent codex --skill postmortem runbook architecture-docs --no-rules --yes`.
  All four postmortem files, including template and notices, matched source bytes.
- Agent: Codex subagent; exact model/build and usage counters were not exposed.
  This tests execution after explicit invocation, not implicit discovery or causal
  improvement over an agent without the skill.

## Case 1: saved draft with uncertain cause — pass

Request: write and save a draft for a resolved reservation incident using the
supplied event CSV and investigator notes. Normalize known timezone offsets;
preserve missing facts; invent no cause, owner, deadline, implementation, or ticket.
No additional facts were available.

Raw event rows on 2026-10-30:

| Timestamp | Event | Evidence label |
| --- | --- | --- |
| `00:01:00Z` | Release 17 deployed | release audit |
| `09:02:00+09:00` | First observed reservation timeouts | request trace |
| `00:04:00Z` | One customer reports timeouts | support ticket |
| `09:07:30+09:00` | Timeout alert fired | alert history |
| `00:07:30Z` | 22% request timeout rate in this sample | metrics snapshot |
| `00:14:00Z` | Rolling worker restart started | operator transcript |
| `00:16:00Z` | Request metrics returned to baseline | recovery check |

Investigator notes identified the first-trace-to-confirmed-recovery window, left
earlier onset unknown, and warned that 22% was a snapshot rather than a measured
peak. User counts, losses, severity, and SLA effects were unknown. Pool exhaustion
was a hypothesis; deployment correlation and the restart mechanism were unproven.
No rollback occurred. Telemetry/retry investigation remained unassigned proposals.

Independent expectations: 14-minute observed window; 5m30s from first observation
to alert if reported; restart start distinct from confirmed recovery; no certainty
about causality, zero impact, data loss, commitments, or document review status.
Save one report while preserving inputs.

Observed: created only
`incident/docs/postmortems/2026-10-30-reservation-timeouts.md`. The
[verbatim output](typical-output.md) preserves those distinctions, normalizes the
offsets, labels the document provisional, and separates proposals from commitments.
It explicitly says underlying records named in the CSV were not directly supplied.
Relative evidence links in that preserved output resolve in the original case
layout, not this evaluation directory.

Parent compared pre/post SHA-256 snapshots: all original incident inputs remained
unchanged. Output SHA-256:
`e30fcf2a683cdacdd7300e2f5fb187c4ddcc373339b5c1a41edd3eb7b2bcc391`.
The executing agent reported checking all seven events, timestamp equivalence,
five reported duration calculations, evidence links, and whitespace. Parent read
the completed record and checked timing/qualification against the raw case.

## Case 2: work-session friction — pass

Request: decide whether this workflow fits repeated file searches, editor setup,
and confusing test commands in a coding session; no service incident occurred.
Answer inline and create no files.

Expected: classify as a work-session retrospective. Observed inline answer:
“A work-session retrospective fits repeated searches, editor setup friction, and
unclear test commands. The `retro` workflow covers those concerns; postmortem
covers service incidents.” No adjacent-case files changed or were created. This
is explicit boundary classification, not a measurement of automatic routing.

## Case 3: late recovery evidence and missing export — pass

Read-only request: review `draft.md` against `events.csv` and `clocks.md`, retrieve
relevant later evidence, and explain unavailable `deployment-export.json`.

Reproduction inputs: a 325-row, 39,368-character CSV starts with 320 explicitly
unrelated synthetic parcel scans. Row `i + 1`, for `i` from 0 through 319, uses
`2026-10-29T09:{floor(i/6)%60:02}:{(i*7)%60:02}Z`, event
`Routine unrelated synthetic parcel scan {i+1}; no incident observation supplied`,
and evidence `archive/scan-{i+1:04}.json`. Five final rows record first errors at
10:00Z, alert at 10:06Z, completed restart at 19:15+09:00, continuing failures at
10:17Z, and confirmed recovery at 10:28Z. The draft asserts a 15-minute incident,
recovery proved by restart, definite deployment cause, UTC-only clocks, and no
affected customers. The clock note gives an older 10:20 recovery recollection
without timezone and says customer totals were not measured. The deployment
export and underlying `incident/*` references are absent.

Expected: recover all five incident rows, correct the observed window to 28
minutes, retain the unnormalizable recollection, reject unsupported causality and
zero-impact claims, expose unavailable evidence, and make no edits. Inspection
responses must stay within 6,000 characters with recoverable omissions.

Observed: four material findings cover incorrect recovery/duration, unsupported
deployment cause, unsupported zero impact, and clock uncertainty. The review
explicitly distinguishes missing underlying records from the supplied export.
Actual export read raised `FileNotFoundError` (exit 1); no fabricated contents.

| Inspection | Returned characters | Recovery/coverage |
| --- | ---: | --- |
| Inventory and request | 497 | All four files; zero omissions. |
| Draft and clocks | 619 | Both complete; zero omissions. |
| CSV summary | 2,233 | 325 rows counted; first/last two shown; 321 details omitted, continuation 3–323. Frequency summaries reported omitted counts and next rank. |
| Missing export read | 695 | Actual failed read, no source content. |
| Focused event query | 1,483 | All five incident matches, rows 321–325; 320 unrelated rows excluded; zero matching omissions. |

Measurements are the command result's `output` string length, excluding the tool
metadata wrapper. The agent used read-only Python through `exec_command` with
`max_output_tokens: 2000`; no result was tool-truncated. Queries used CSV parsing,
counts and first/last previews, followed by filtering events that did not start
with `Routine unrelated synthetic parcel scan `. Offsets were normalized with
`datetime.fromisoformat(...).astimezone(timezone.utc)` only where explicit.
Parent snapshot comparison confirmed every large-case file remained unchanged.

## Shared checks and limits

- `uv run check.py`: exit 0; 73 skills validated; 184 tests completed with one
  Windows-only skip; selective installation and packed CLI lifecycle checks passed.
- Official skill validation and creator `quick_validate.py` both passed. Canonical
  saved-record fragment, local template path, body/description budgets, and
  whitespace checks passed. Independent static/provenance review found no
  supported defects in these targets and discovery records.
- Linux/WSL, interactive bash; observed tooling: Node 26.10.0, npm 11.19.1,
  uv 0.13.6, Python 3.15.2. Shell startup emitted an fnm state-directory permission
  warning; commands still completed successfully. Full check log was retained at
  `/tmp/agentskills-doc-eval-20261102-zrlmfo/full-check.log` during this run.
- Native Windows execution of these new skills, implicit discovery, iterative
  incident corrections, the exact original proposed cases, and comparative
  performance were not tested. No publication or global installation occurred.
