---
name: architecture-docs
description: Document or review current system boundaries, runtime interactions, and deployment from code and operational evidence.
license: MIT
metadata:
  author: jinyongp
  category: workflow
---

# Architecture Docs

Choose the view that answers the reader's question. Show who uses the system,
which units run independently, and where data and responsibilities cross
boundaries. A library import alone establishes neither a service nor an active
flow. Trace interactions through actual wiring and label their direction and
purpose.

Cite the relevant revision and environment. Distinguish configured deployment
from observed runtime, proposed design from current behavior, and inference
from fact. Link recorded decisions for rationale. When inspecting large trees,
page through at most 100 paths and 8,000 characters at a time. Keep exact paths,
counts, omissions, and continuation queries. Resolve missing evidence or qualify
the affected claim.

Review without edits, identifying misleading claims and their sources. On
updates, reconcile affected diagrams, prose, and links while preserving decision
history. Flag unrendered diagrams. For a requested new file without project
conventions, adapt [this template](templates/architecture.md.tmpl) in
`ARCHITECTURE.md`. Documentation grants no authority to change the system.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
