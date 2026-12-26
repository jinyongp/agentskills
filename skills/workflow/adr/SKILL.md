---
name: adr
description: Create, review, or supersede Architecture Decision Records (ADRs) for significant technical choices.
license: MIT
metadata:
  author: jinyongp
  category: workflow
---

# Architecture Decision Records

Explain the choice, what ruled out other viable options, and the tradeoffs
accepted. Cite the decision source. Code alone cannot establish
intent, approval, dates, or participants. Keep unknowns explicit.

**Status.** Use the project's conventions. An unsettled choice stays proposed.
Separate the record date from the decision date and acceptance from implementation.

**History.** Revise drafts in place. Preserve accepted reasoning. Record a changed
choice in a new ADR unless the project uses living records.
A proposed replacement leaves the original current. On
acceptance, mark the old ADR superseded, link both ways, and update any index.
Deprecate an obsolete choice without a successor. Broken, circular, or conflicting
links leave the current policy unresolved.

For review, locate consequential gaps without editing. Draft inline unless
saving is authorized. Follow existing names and paths, defaulting to `docs/adr/`.
For a new ADR without a project format, adapt [this template](templates/adr.md.tmpl).
Recording a decision grants no authority to implement or publish it.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
