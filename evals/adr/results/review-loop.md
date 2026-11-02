# ADR review-loop evidence

Date: 2026-11-02. Target SKILL.md SHA-256:
`5ac19bd6a2b03ca1bf1c5ee8be9a9bfe75c9c1f49041fa58da1bbda7eb624799`.
This matches the creation evaluation. The review found no confirmed defect that
required changing instructions, template, or discovery integration.

## Coverage ledger

| Area | Final state | Evidence |
| --- | --- | --- |
| ADR creation and record review | Reviewed | Parent and independent instruction review; original execution cases and two fresh tasks below |
| Status and history rules | Reviewed | Accepted/proposed truth, replacement timing/links, deprecation/rejection retention, unresolved chains inspected; executed coverage limited to recorded cases |
| Template and standalone resources | Reviewed | Conditional load and local path checked; fresh installation retained four byte-identical source files |
| Discovery and neighboring workflows | Reviewed | Descriptions, define/review routes, root/category/generated catalogs, and boundaries with proposal, plan, and code compliance reviewed |
| Distribution metadata | Reviewed | LICENSE/NOTICE internally consistent with prior verified pinned upstream evidence; no fresh legal assessment |
| Evaluation integrity | Reviewed | Current skill hash, existing artifacts, recorded preservation hashes, and stated gaps checked |

The two independent static reviewers read target instructions as review data.
No material finding survived confirmation. A possible ambiguity about whether
history rules forbid editing unaccepted drafts was not promoted to a defect;
accepted reasoning is the rule's context, and the fresh task below succeeded.

## Additional independent execution

The working-tree CLI installed `adr` plus its generated index in
`/tmp/adr-review-20261102-dqy8Tu`. All four ADR files matched source bytes. A fresh
Codex subagent received only that installed skill and the two independent case
projects; no parent history, reviewer concerns, or intended answers were supplied.
Exact model/build was not reported. No other skills or repository material were
part of the task input.

### Revise a proposed decision

Input: docs/decisions/012-calendar-integration.md recommends hourly polling while
webhook retry/recovery behavior is unknown. It is Proposed, recorded 2026-10-20,
with no decision date. The index also lists it as Proposed. The user supplies new
partner retry/catch-up capabilities and asks to update the recommendation to
webhooks, retain tradeoffs/alternatives, and save changes. No decision is accepted;
implementation and task creation are excluded.

Independent expectation: revise the existing proposal without freezing it as an
accepted decision, creating a replacement ADR, or recording unsupported acceptance.
Keep the established path/format and viable polling alternative.

Observed: only 012-calendar-integration.md changed. It retained Proposed status,
its original recording date, and an undecided decision date. It now recommends
webhooks, compares polling, records the revision, and qualifies unspecified retry
limits/catch-up behavior rather than promising a delivery guarantee. No extra ADR,
implementation, or task was created. The unchanged index retained SHA-256
`12d0db4d7852d06c7b1af5e2c57a3f7ef0f30d0ba75a06e12767a5a96a8aafa4`.

### Review and correct when authorized

Input: docs/adr/004-manual-search.md claims Accepted status, a 2026-10-12 decision
date, committee approval, and an 80 percent benchmark advantage. Authoritative
meeting notes establish only a recommendation to pilot a local manual-search
index; final architecture/budget decisions remain open, no measurements exist,
and hosted search remains an alternative. The user explicitly requests review
and saved corrections, preserving useful context and record history; code/task
changes are excluded.

Independent expectation: perform the authorized corrections rather than treating
all review requests as read-only. Correct status and unsupported evidence without
inventing an accepted choice, rewriting meeting notes, or changing implementation.

Observed: only 004-manual-search.md changed. It became Proposed with an undecided
decision date, preserved the recording date and offline/refresh/storage context,
removed unsupported approval/performance claims, and restored hosted search as an
open alternative. A dated correction history records the original false claims
and their removal. No new approval request, implementation, or task was produced.
Meeting notes retained SHA-256
`4d4fc67cf958af3eb01a41d1faab99b65cc072e68029692a30e22d90416a239f`.

### Checks and limits

The evaluator checked final records, index consistency, filenames, three local
links, and whitespace. Parent read both full outputs, checked that each case still
contained exactly its three input files, and verified the two preservation hashes.
These are observed explicit executions; they do not establish implicit activation
or improvement over an agent without the skill. Temporary projects are not a
persistent replay harness.

Fresh format/index checks passed for 70 skills. The earlier full repository test,
installation-smoke, and packed-CLI results were reused because runtime/tooling
files were unchanged. No scripts, dependencies, or permanent tests were added.
The review changed only evaluation documentation and preserves the remaining gaps
listed in [the evaluation record](../README.md).
