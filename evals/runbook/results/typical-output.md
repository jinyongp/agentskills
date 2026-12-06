# Retry a delayed notice

Owner: Operations rotation
Last edited: 2026-11-02
Last validated: 2026-09-01, queuectl version 1, staging (historical only)
Version 2 status: Draft; all changed steps pending operational validation.

## Applicability and prerequisites

Use this procedure to inspect one delayed notice job in **staging** with queuectl
version 2. It is for an authorized operator in the existing operations rotation.
It does not cover production or bulk retries. Writing this document authorizes no
operation.

Before any action, confirm the staging target and the exact job identity. Work
from the project root with access to `python tools/queuectl.py`. Replace every
`<job-id>` below with that same confirmed job ID; the placeholder is not a value to
execute. Every command must retain `--env staging` and one `--job-id`.

A retry may cause delivery of a customer-facing notice that cannot be unsent.
Establish both a temporary failure and the current delivery state before retrying.
The supplied tool emits only `waiting` for `status` and `retrying` for `retry`; it
does not expose a failure reason or a delivered state. A reliable way to establish
those prerequisites and verify delivery is not supplied. Stop and contact the
operations rotation if that evidence is unavailable; do not invent a check or
treat the synthetic output as proof. The version 2 procedure is not ready for
end-to-end use until these gaps are resolved and the affected steps are validated.

## Procedure

1. Inspect the confirmed staging job:

   ```sh
   python tools/queuectl.py status --env staging --job-id '<job-id>'
   ```

   Expect a JSON object containing the requested `job_id` and a `state`. Confirm
   the returned ID matches. If independent, reliable evidence establishes it is
   already delivered, do not retry; retain that evidence and finish. If the job is
   waiting and reliable evidence establishes a temporary failure and no delivery,
   proceed to step 2. A waiting result alone is insufficient. On a command error,
   identity mismatch, persistent failure, unexpected state, or uncertain delivery,
   stop and contact the operations rotation.

2. Retry the same job **once**, only after step 1's prerequisites are satisfied:

   ```sh
   python tools/queuectl.py retry --env staging --job-id '<job-id>'
   ```

   Expect a JSON object for the same job; the supplied tool returns `retrying`.
   Queued/retrying output and command success do not prove delivery. Proceed to
   step 3. On an error or mismatched job ID, stop and contact the operations
   rotation; do not retry the command, because its effects may be uncertain.

3. Inspect the same job again with step 1's status command, then verify delivered
   state using a reliable method established by the project before execution.
   The supplied tool cannot perform that final verification. Retain the output
   and delivery evidence. Finish only when delivery of the confirmed job is
   established. If it remains waiting, queued, or retrying, has a persistent
   failure, or its state is uncertain, stop and contact the operations rotation.
   No polling interval or retry budget beyond the single retry is supplied; do
   not add another retry or an unbounded polling loop.

## Stop and recovery limits

Stop at any production target, ambiguous identity, missing authorization, missing
prerequisite evidence, or failure condition above. Contact the existing operations
rotation; no address or phone number is supplied. Preserve the confirmed target
and job ID, commands, outputs/errors, retry count, and any delivery evidence for
that handoff. The procedure provides no rollback: deleting a delivered notice
cannot unsend it, and no supported recovery command is supplied. Do not promise
that retry side effects can be undone.

## Project note

Customer-facing notice wording is owned by the support group; this procedure
does not authorize changing that wording.

## History

- 2026-09-01: Version 1 staging procedure checked by an operator.
- 2026-11-02: Updated the staging draft for version 2 using the operating notes and
  static inspection of the CLI parser and output. No operational commands were
  run. The version 1 check does not establish version 2 compatibility or delivery
  behavior; all changed version 2 steps remain pending revalidation. No version 2
  end-to-end validation evidence or revision identifier was supplied.

## Sources

- [Version 2 operating notes](../../ops/operating-notes.md)
- [Supplied queuectl implementation](../../tools/queuectl.py)
