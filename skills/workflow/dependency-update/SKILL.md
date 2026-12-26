---
name: dependency-update
description: Update selected packages or runtimes, resolve compatible versions, and verify consumers. Recommendations alone do not authorize installation.
license: MIT
metadata:
  author: jinyongp
  category: workflow
---

# Dependency Update

Compare the requested target with declared, resolved and installed versions.
If already satisfied, report the evidence and stop. Verify publication and
migration notes against the intended registry and upstream project. Respect
pins, prerelease policy and supported consumers.

Use the project's manager and configuration to change only what the goal
requires, including coupled packages or consumer migrations. Regenerate locks
with their owning tool. Investigate warnings or unexpected churn before accepting
the diff. Preserve unrelated work, credentials and integrity checks.

- For target choices or peer and platform conflicts, see
  [references/compatibility.md](references/compatibility.md).
- For uncertain workspace ownership, lock drift or resolution failures, see
  [references/resolution.md](references/resolution.md). Avoid forcing a result
  or discarding locks to bypass errors.
- For advisories, suspicious hooks or integrity failures, use
  [references/supply-chain.md](references/supply-chain.md). Trace the affected
  path and verified fix. Never run suspicious hooks to investigate them.

Advice alone authorizes no installation. Keep global changes and deployment
within explicit scope. Report actual version changes, lock consistency and
affected build or runtime checks. Identify any unverified targets.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
