---
name: adr
description: "Create, review, and supersede Architecture Decision Records (ADRs), preserving context, alternatives, consequences, status, and decision history. Use to record or revisit significant technical decisions; code compliance review is separate."
license: MIT
metadata:
  author: jinyongp
  category: workflow
---

# Architecture Decision Records

Create, review, or replace ADRs to preserve choices, evidence, and accepted
tradeoffs. Honor requested language and project conventions. Code compliance
review is separate.

## Core rules

- **Record the actual decision.** Separate confirmed facts, assumptions, options,
  and open questions. Code shows what exists, not why. Do not
  invent rationale, decision dates, participants, measurements, or approval.
- **Status follows evidence.** Default an undecided choice to `proposed`; use
  `accepted` only with an established decision. Distinguish a retrospective record's
  creation date from an unknown decision date. Acceptance does not prove implementation.
- **Preserve history.** Keep accepted reasoning intact. Add dated corrections or
  clarification; a changed choice gets a new ADR with reciprocal replacement links.
  Follow an explicitly established living-document convention instead when applicable.
- **Stay scoped.** Suggest ADRs for durable structural, operational, compatibility,
  or hard-to-reverse choices; avoid imposing them on routine work. Honor explicit
  recording requests. Record review makes no edits; recording authorizes neither
  implementation nor publication. Do not add approval steps already satisfied.

## Workflow

1. **Locate context.** Establish the requested choice and draft, review, or lifecycle
   action. Find existing ADR paths, index, naming, statuses, and related constraints.
   Start with filenames/index metadata, then relevant records and replacements.
   Bound large listings; report counts, omissions, and how to retrieve needed pages.
   A partial scan cannot establish that no related decision exists.
2. **Recover reasoning.** Identify the problem, decision drivers, constraints,
   alternatives, choice, and positive and negative consequences.
   Include keeping the current approach when viable. Cite supporting evidence and
   qualify changing facts with dates. Ask only about consequential gaps unavailable
   from supplied sources; otherwise mark them unknown without inventing a decision.
3. **Draft or review.** Keep one independently changeable decision per record.
   Use the project's format; otherwise, when drafting, read
   [templates/adr.md.tmpl](templates/adr.md.tmpl) as a starting structure, omitting
   irrelevant fields. Explain why alternatives lost against the drivers.
   Keep detailed implementation plans separate unless requested. For review, report
   consequential gaps with record locations and corrections; do not rewrite files.
4. **Maintain lifecycle.** Resolve replacement chains to the currently applicable
   decision. Missing targets, cycles, or conflicting statuses remain explicit;
   do not claim a resolved policy or update dependent records from them. A proposed
   replacement leaves the accepted record current. Once replacement is accepted,
   mark the old record `superseded`, link both ways, and update the index if present.
   Use `deprecated` when obsolete without a replacement; retain rejected proposals.
5. **Check the result.** Verify evidence/status agreement, links, unique filenames
   or numbers, and index consistency. Preserve unrelated records and rationale.
   Report changes, gaps, and checks run.

## Result

Return an inline draft or review unless saving is authorized. Saved ADRs follow
project paths; use `docs/adr/` only as a fallback for authorized creation. Report
exact paths and remaining gaps. Task evidence follows the saved-record convention.

## Saved records

Save only when requested or needed by this workflow. User/project paths take
precedence; default: `<project-root>/.agents/artifacts/<run-id>/<skill-name>/`.
Use a UTC timestamp plus unique suffix for a new run; reuse an explicitly shared ID.
Add a short `summary.md` linking raw evidence when useful. Preserve existing files
unless updating them was requested. Return exact paths; commit or publish records
only when requested. Disposable command files use OS temp.
