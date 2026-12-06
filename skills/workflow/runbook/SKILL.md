---
name: runbook
description: "Create, review, or maintain reusable operational runbooks with applicability, diagnostic branches, grounded actions, stop criteria, recovery limits, and validation history. Use for operational procedures; writing one does not execute it."
license: MIT
metadata:
  author: jinyongp
  category: workflow
---

# Runbook

Create, review, or maintain reusable procedures for planned operations or incident
response. Preserve project format, audience, terminology, and requested scope.

## Core rules

- **Ground actions.** Trace commands, targets, thresholds, and contacts to supplied
  or inspected evidence. Label placeholders and unverified steps; do not invent
  commands, versions, owners, or recovery guarantees. A draft can expose gaps
  without pretending it is ready for execution.
- **Keep authority scoped.** Writing or reviewing a runbook authorizes no live
  operation. Separately requested execution stays within its explicit target and
  bounds; stop at mismatched targets, missing authority, or stated stop criteria.
  Review-only requests produce findings without editing the procedure.
- **Preserve validation history.** Last edited and last validated are different.
  Record what revision, steps, environment, method, and result were actually
  checked. Drafting or static review is not operational validation. Changed steps
  or dependencies invalidate relevant verification; retain prior dated evidence
  with its original scope and mark affected steps pending revalidation.

## Build an executable procedure

1. **Establish applicability.** Identify objective, operator, trigger or symptoms,
   supported target/environment, and when another procedure applies. Recover
   existing runbooks, naming, related alerts, and constraints. General documentation
   or prerequisites for one release alone do not need a reusable runbook.
2. **Inspect evidence.** Read relevant configuration, scripts, interfaces, and
   operational records. Start with paths/headings; request pages of at most 4,000
   characters with counts, omissions, and the next range or query. Retrieve needed
   sections before claiming coverage. Fetch oversized records separately, preserving
   exact commands, paths, and errors. Missing or conflicting evidence remains a gap.
3. **Draft or assess.** Follow the existing structure. For a new procedure without
   one, read [templates/runbook.md.tmpl](templates/runbook.md.tmpl) and adapt it.
   Put target confirmation, access/tools, dependencies, required values, and impact
   before affected actions. Give each step its exact action, expected observation,
   decision branch, and next step. Define bounded retries, stop/escalation conditions,
   completion checks, and evidence to retain. Name contacts only when established.
4. **Limit recovery claims.** State supported recovery steps, their prerequisites,
   and irreversible or external effects. Reverting code need not restore data or
   undo messages. If safe recovery is unknown, say where to stop and what expertise
   or evidence is needed; do not manufacture a rollback command.
5. **Check and maintain.** Check links, variables, branch reachability, failure paths,
   and agreement with sources. Rehearse only in an authorized suitable environment;
   do not perform production actions merely to validate prose. Report actual checks
   separately from proposed ones. On updates, revisit affected branches, alerts,
   linked procedures, and validation evidence; preserve unrelated operator notes.

## Deliver

Return an inline draft or scoped findings by default, with evidence and readiness
gaps. Authorized reusable files follow project paths; otherwise use `docs/runbooks/`.
Report exact saved paths, changes, checks, and unverified steps. Supporting task
evidence follows the saved-record convention below.

## Saved records

Save only when requested or needed by this workflow. User/project paths take
precedence; default: `<project-root>/.agents/artifacts/<run-id>/<skill-name>/`.
Use a UTC timestamp plus unique suffix for a new run; reuse an explicitly shared ID.
Add a short `summary.md` linking raw evidence when useful. Preserve existing files
unless updating them was requested. Return exact paths; commit or publish records
only when requested. Disposable command files use OS temp.
