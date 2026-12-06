---
name: architecture-docs
description: "Create, review, or update current system architecture documentation from code, configuration, and supplied evidence. Capture boundaries, runtime units, interactions, and deployment views; decision rationale and implementation planning are separate."
license: MIT
metadata:
  author: jinyongp
  category: workflow
---

# Architecture Docs

Create, review, or update current architecture documentation from code,
configuration, infrastructure definitions, and supplied evidence.

## Core rules

- **Qualify claims.** Distinguish observed facts, inferences, and unknowns; cite
  sources and relevant revision/environment. Code presence does not prove production
  deployment. Separate configured/intended topology from observed runtime state;
  do not invent actors, protocols, ownership, or rationale.
- **Model runtime responsibilities.** A repository need not be a whole system.
  Distinguish runnable/deployable applications and data stores from libraries,
  packages, and internal components. A C4 container need not be a Docker container.
- **Keep the task boundary.** Review-only makes no edits. Documentation authorizes
  neither redesign nor implementation. Label requested proposed designs. Preserve
  accepted limits and ADR history; link decisions rather than inventing motives.
  Repository inventories, single execution journeys, and general prose are separate.

## Workflow

1. **Set the view.** Recover audience, use case, boundary, environment, existing docs,
   formats, and related decisions. Inspect available sources before asking about
   consequential gaps; continue useful work with explicit unknowns.
2. **Inspect selectively.** Start with filenames and summaries, then entrypoints,
   manifests, routes, clients, persistence, messaging, configuration, and deployment
   evidence relevant to the view. Limit each inspection to 100 paths and 8,000
   characters; paginate needed detail within those limits. Report total
   counts, omissions, and the next page/query; retain exact paths. A partial scan
   cannot establish absence. Explain unreadable/missing sources and their impact.
3. **Connect responsibilities.** Identify actors, external systems, runtime units,
   data ownership, and boundaries. Substantiate material interactions through wiring:
   direction, purpose/data, transport, and sync/async behavior where known.
   Dependencies alone do not prove active flows.
4. **Choose useful views.** Select context, runtime/container, focused component,
   interaction, or deployment views for the reader's question. Avoid forced C4 levels
   and folder dumps. Keep abstractions consistent; label elements, boundaries,
   arrows, scope, and uncertainty.
   For a new document without an established format, read
   [templates/architecture.md.tmpl](templates/architecture.md.tmpl); adapt only useful
   sections. Deployment views name the environment and evidence status.
5. **Draft, update, or review.** Use existing paths and conventions. An authorized
   new document defaults to `ARCHITECTURE.md`, or the existing `docs/architecture/`
   convention. Update affected prose, diagrams, evidence, and links together;
   preserve unrelated content and accepted decisions. Review findings identify the
   claim, evidence/conflicts, consequence, and correction without edits.
6. **Verify.** Reconcile entities and relationships across affected views,
   narrative, links, and sources. Check diagrams with existing project tools when
   available; disclose unrendered diagrams. Verify qualifiers match evidence and
   report scope/evidence gaps and checks actually run.

## Deliver

Return requested docs/review with exact saved paths, changes, gaps, and checks.
Save only when authorized. Architecture docs keep project destinations; task
records follow the convention below.

## Saved records

Save only when requested or needed by this workflow. User/project paths take
precedence; default: `<project-root>/.agents/artifacts/<run-id>/<skill-name>/`.
Use a UTC timestamp plus unique suffix for a new run; reuse an explicitly shared ID.
Add a short `summary.md` linking raw evidence when useful. Preserve existing files
unless updating them was requested. Return exact paths; commit or publish records
only when requested. Disposable command files use OS temp.
