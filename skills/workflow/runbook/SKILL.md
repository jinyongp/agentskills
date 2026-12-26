---
name: runbook
description: Draft, review, or maintain reusable operational procedures with checks, stop conditions, and recovery limits.
license: MIT
metadata:
  author: jinyongp
  category: workflow
---

# Runbook

State when the procedure applies and how to confirm the target, access,
prerequisites, and impact before acting. Ground commands, thresholds, and contacts
in actual sources. Mark missing values and unsafe gaps. For large sources, use
pages of up to 4,000 characters with counts, omissions, and continuation queries.
Retrieve oversized records separately, preserving exact commands and paths.

**Decisions.** Pair actions with expected observations. Explain what changes the
next action, when to stop or escalate, and how to confirm success. Give only
supported retry limits and recovery steps. If safe recovery is unknown, specify
where to stop. A code revert may leave data changes or messages intact.

**Validation.** Distinguish editing and static review from rehearsal or execution.
Keep prior checks with their date, revision, steps, environment, and result.
When an action or dependency changes, revisit affected branches and linked alerts,
and flag checks that need repeating.

Review without edits. Draft inline unless saving is authorized. For a new runbook
without project conventions, adapt [this template](templates/runbook.md.tmpl)
under `docs/runbooks/`. Writing grants no execution authority. Run only separately
authorized steps and stop on target mismatch, missing permission, or a stop condition.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
