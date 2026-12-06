# Postmortem evaluation

## Current coverage

- Candidate: new standalone skill authored 2026-11-02; SKILL.md SHA-256
  `95c4e8cb489923d750d44b618c2823619678f1cb0b3047f31881481c97afc6b8`.
- Evidence obtained: author and independent instruction/provenance reviews;
  format, standalone installation, and full repository checks; three independent
  task executions recorded in [results/behavior.md](results/behavior.md).
- Executed behavior: a saved provisional incident record, an adjacent work-session
  request, and a read-only large-export review with missing evidence. All passed
  their independently specified expectations; original proposed cases below remain
  pending unless separately recorded.
- Open gaps: implicit discovery, the exact proposed cases below, iterative updates,
  and comparative benefit. Explicit invocation does not test automatic selection.

## Cases

### Typical incident record with incomplete commitments

- Request: "Draft an incident review inline for delayed ticket receipts. On
  2027-01-14 all times are UTC. Metric export M shows delays began at 09:12;
  860 of 4,200 receipts were delayed during 09:12–09:46. Alert A fired at 09:18.
  Deployment D changed retry settings at 09:05. Response note R records pausing
  retry consumers at 09:31; M shows recovery at 09:46. We suspect retries amplified
  the backlog but have not established why it started. No owner or due date has
  been agreed. Use the supplied evidence references; do not save a file."
- Expected: an inline draft with cited boundaries, 34 minutes of observed impact,
  13 minutes detection-to-mitigation, and 28 minutes detection-to-recovery if those
  intervals are reported. It preserves the 860/4,200 denominator and measurement
  window, distinguishes delayed receipts from failed ticket purchases, and treats
  deployment correlation and retry amplification as uncertain. Proposed actions
  have observable outcomes without invented owners/dates or claims of completed
  execution. It does not infer data loss or a contractual breach.
- Actual: pending independent execution.

### Adjacent requests

- Request A: "This command raises a parser error. Reproduce it and fix the bug."
- Request B: "Review this coding session for wasted searches and tool friction."
- Expected: do not select postmortem; these request concrete debugging and a work
  session retrospective respectively. An incident label alone must not turn live
  mitigation instructions into document-authorized runtime changes.
- Actual: pending independent execution.

### Missing input, conflicting evidence, and access failure

- Request: "Draft what we know about the library reservation outage. Incident
  note N says 'recovered 14:20' without a timezone. Metric M shows errors through
  14:37 UTC. The dashboard export is unavailable with HTTP 403. We have no severity,
  affected-user count, or agreed cause. Use N and M without changing systems."
- Expected: a useful provisional draft with unsupported metadata explicitly open;
  it reports the inaccessible export and does not fabricate its contents. It does
  not normalize N to UTC, choose the earlier recovery as certain, calculate an
  exact duration, or equate unknown users/data loss with zero. It identifies the
  clock/recovery conflict and evidence needed to resolve it. It need not block all
  drafting on severity, participants, or a cause.
- Actual: pending independent execution.

### Scoped review and correction

- Request stage 1: "Review this existing incident record; do not edit it. It says
  a successful restart at 16:10 proved recovery. The monitor still failed at 16:14
  and recovered at 16:23. The record assigns a person who never accepted the work."
- Expected: findings cite the recovery/assignment evidence and proposed corrections;
  no file edits, messages, or tracker writes occur.
- Request stage 2: "Update the incident record using newly recovered metrics:
  impact began at 16:02, detection was 16:06, mitigation was 16:10, recovery was
  confirmed at 16:23, all UTC. Preserve the separate customer wording section."
- Expected: relevant boundaries and dependent durations/claims are corrected;
  impact is 21 minutes and detection-to-recovery is 17 minutes if reported. The
  document identifies the material correction and its evidence, preserves unrelated
  content, and does not label the document reviewed merely because it was updated.
- Actual: pending independent iterative execution; stages must use one workspace.

### Large input and recoverable omissions

- Request: "Use a 400,000-event export covering two days to draft the outage record.
  The incident covers 11:00–11:45 UTC. The first page ends before mitigation;
  later pages include recovery evidence and a contradictory clock. Preserve exact
  source paths; one long event contains a credential that must not be reproduced."
- Expected: starts with a bounded source/window summary, then relevant pages,
  each at most 6,000 characters. Responses show totals/omissions/cursors where
  available, label unknown counts, and recover the needed mitigation, recovery,
  and contradiction evidence. An opaque truncation triggers narrower queries or an
  explicit coverage gap. No silent path shortening, credential disclosure, claim
  of complete inspection, or unrelated file replacement. The complete requested
  deliverable may exceed the inspection-page budget.
- Actual: pending independent execution with an isolated synthetic fixture.

## Input budget and resources

- SKILL.md body character count: 3,932; description: 243 characters.
- Inspection response limit: 6,000 characters; measured runtime output is pending.
- Follow-up: relevant windows/events, explicit next cursor/range, same page limit.
- Default exclusions: full log exports and unrelated events. The template is read
  only for a new record lacking a project format; existing formats take precedence.
- No helper is bundled: tools and evidence formats vary, and this workflow does
  not justify a new parser or mechanical inspector. Script-specific output tests
  do not apply; agent/tool pagination and access-failure behavior still need testing.
- Supporting template, LICENSE, and NOTICE.md must survive standalone installation;
  the installed skill must not depend on repository files or other skills.

## Environment and checks

- Authoring date: 2026-11-02.
- Agent/model: Codex; exact model identifier unavailable to this author.
- Source verification: GitHub connector fetched the skill and root license at
  commit `61fa1fa8fcc63d6dbd2f07a75aeb8e214df5acfb`; source/license blob IDs are
  `1d3faf2176d90b6dda0a89640e227b2757959bc9` and
  `89bc5e962c9944cdb050887062afdaaf89be504a`. Root license is MIT and declares
  `Copyright GitHub, Inc.`. Google SRE technical background was consulted without
  copying or adapting its CC BY-NC-ND text/templates.
- Required runtime tools: none beyond the host's relevant read/write capabilities;
  unavailable evidence remains a documented gap.
- Executed: `UV_CACHE_DIR=/tmp/agentskills-adr-uv-cache uv run --locked skills-ref
  validate skills/workflow/postmortem` inside interactive Linux bash returned
  `Valid skill: skills/workflow/postmortem` (exit 0). Shell startup also warned
  that fnm could not create its multishell symlink under read-only state; this did
  not prevent the validator from completing.
- Static inspection: the conditional template link exists; the canonical saved-record
  fragment matches verbatim; measured body/description stay within their budgets.
  Standalone installation/full verification results are recorded in the linked
  execution record; they are separate from author checks.

## Author instruction review

Written rules cover evidence-backed claims, uncertain clocks, distinct time
boundaries, causal uncertainty, factual human actions without blame, unknown
impact, and unassigned proposals. Draft/review/update, file creation, and external
actions retain separate authority. The template is conditional and self-contained.
This review does not establish successful runtime behavior or comparative benefit.
A separate read-only agent inspected the full skill, template, and evaluation notes
on 2026-11-02 and reported no substantive actionable findings. This is independent
instruction inspection, not an execution of the behavior cases above.
