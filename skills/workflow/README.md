# Workflow

Choose the skill that fits the requested outcome.

<!-- skills:start -->

## Understand and plan

- [survey](survey/SKILL.md) — Map a repository or trace one behavior through the code without running it.
- [architecture-docs](architecture-docs/SKILL.md) — Document and maintain current system boundaries, runtime units, and interactions.
- [research](research/SKILL.md) — Investigate an external question using primary evidence.
- [domain-modeling](domain-modeling/SKILL.md) — Resolve ambiguous business terms and rules.
- [proposal](proposal/SKILL.md) — Draft a proposal or independently assess one you received.
- [adr](adr/SKILL.md) — Create, review, and supersede architecture decision records while preserving status and rationale.
- [spec-generator](spec-generator/SKILL.md) — Turn an idea or rough notes into product behavior, roles, scope, and feature flows.
- [plan](plan/SKILL.md) — Plan a change, prepare a checklist, or register agreed tasks on request.

## Implement and troubleshoot

- [implement](implement/SKILL.md) — Build an agreed feature, fix, or refactor.
- [debug](debug/SKILL.md) — Diagnose bugs, command errors, or CI failures and verify authorized fixes.
- [image-artifact-repair](image-artifact-repair/SKILL.md) — Detect and reduce lettering halos and color blotches on locally uniform raster surfaces.
- [dependency-update](dependency-update/SKILL.md) — Update selected dependencies and verify compatibility.
- [api-design](api-design/SKILL.md) — Design or review a consumer-facing interface.
- [db-migrate](db-migrate/SKILL.md) — Prepare or run a scoped schema change or data migration.

## Review and verify

- [code-review](code-review/SKILL.md) — Map a change for review, report defects, or fix and recheck them when authorized.
- [dependency-review](dependency-review/SKILL.md) — Assess dependency adoption and changed package tradeoffs.
- [security-review](security-review/SKILL.md) — Trace exploitable defects across a security boundary.
- [verify](verify/SKILL.md) — Run checks, draft manual QA steps, or assess readiness from existing evidence.
- [preflight](preflight/SKILL.md) — Identify deployment prerequisites and operational actions.
- [runbook](runbook/SKILL.md) — Write and maintain reusable operational procedures with checks, failure branches, and recovery limits.

## Test

- [test](test/SKILL.md) — Assess coverage or write unit, integration, contract, end-to-end, and property tests.
- [test-maintenance](test-maintenance/SKILL.md) — Reduce suite cost while preserving failure detection.

## Measure and carry work forward

- [optimize](optimize/SKILL.md) — Benchmark performance or improve a measured bottleneck when requested.
- [handoff](handoff/SKILL.md) — Prepare or resume work across sessions.
- [retro](retro/SKILL.md) — Review observed workflow friction and propose improvements.
- [postmortem](postmortem/SKILL.md) — Preserve incident impact, timelines, contributing factors, response, and follow-up proposals from evidence.

<!-- skills:end -->

## Install

Run from the target project; replace `survey` with one or more names above:

```bash
npx @jinyongp/agentskills@latest add --agent codex --skill survey
```

See [installation requirements and alternatives](../../README.md#quick-start).

[Authoring guide](../../CONTRIBUTING.md) · [All skills](../../README.md)
