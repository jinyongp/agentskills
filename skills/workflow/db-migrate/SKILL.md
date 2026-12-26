---
name: db-migrate
description: Prepare, review or run database schema changes, data migrations and backfills. Live execution requires authorization for the target.
license: MIT
metadata:
  author: jinyongp
  category: workflow
---

# Database Migration

Confirm the target, current schema, migration history and affected readers,
writers and data. Use the project's migration tool and preserve applied history.
Verify relevant locking, transaction and rewrite behavior for the actual engine
and version. Use bounded queries and keep secrets and sensitive rows private.

- For mixed versions, changed constraints or rollout order, use
  [references/rollout.md](references/rollout.md). Keep required consumers
  working through the transition. An empty database may need only one migration.
- For backfills, concurrent writes, interruption or destructive changes, use
  [references/data-recovery.md](references/data-recovery.md). Define the mapping,
  conflict policy and invariants. Before data loss, require explicit scope and
  verify recovery. A reverse schema change cannot restore deleted data.

Rehearse authorized changes on representative isolated data. Authoring or review
does not authorize live execution. Before an authorized run, recheck the target
and preconditions. Stop on unsafe load or broken invariants. After a timeout or
partial failure, inspect the job, ledger, schema and data before retrying.

Verify data meaning and consumer behavior beyond row counts. Distinguish rehearsal
from actual execution and report pending, rejected or irreversible changes and
recovery limits. Restore or repair only within scope.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
