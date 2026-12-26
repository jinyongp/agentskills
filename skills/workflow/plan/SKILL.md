---
name: plan
description: Plan an implementation, turn agreed work into tasks or a checklist, or register tasks on request.
license: MIT
metadata:
  author: jinyongp
  category: workflow
---

# Plan

For a new plan, check what the existing code and tests already cover. If
they meet the goal, show how to use it. Otherwise describe the smallest
complete change and how to verify it. Reuse existing code, tools and patterns.
Add a layer or dependency only for a concrete gap.

Keep responsibilities clear. Preserve access controls, data integrity,
compatibility, failure handling and agreed exclusions. Never turn assumptions
into requirements. Ask only when an unresolved choice changes the result or
risk and blocks the next step.

Keep drafts inline unless asked to save them. Planning alone authorizes no
implementation or task registration.

- For a task queue, dependencies or migrations, see [work units](references/work-units.md).
- To preserve a plan as a checklist, see [checklists](references/checklists.md).
- Only when asked to register tasks, see [registration](references/registration.md).

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
