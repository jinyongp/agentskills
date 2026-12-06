# Focused behavior checks

Use for a limited boundary, failure, state, or dependency review, or when a
consequential change relies on behavior beyond the diff.
Keep the selected checks and coverage explicit; a clean targeted pass is not a
complete review of an otherwise uninspected change.

Identify the facts the change most depends on for safe behavior. For each
material fact, name what would break if it were false and choose the smallest
check at the actual consumer or boundary that could disprove it. For example,
when renaming a configuration key with compatibility promised, run the normal
command against an old configuration and check the effective value. Inspect the
pinned implementation or contract when a live check is impractical. Report the
evidence obtained and the remaining gap. Continue reviewing the agreed scope.

- Follow accepted inputs into their consumers. Check parsing, validation, ownership,
  and meaningful limits where the changed path relies on them. A missing local
  validator is not a defect if the actual trusted boundary enforces the contract.
- Trace fallible operations through recovery. Account for global handlers, queue
  retry semantics, and caller-visible failure outcomes. Flag a lost outcome or
  unsupported recovery assumption, not every absent local catch statement.
- Verify external interfaces against the receiver, installed version, and actual
  registration/dispatch. Inheritance, generated code, and dynamic extensions can
  supply a method; a failed text search alone cannot prove it is nonexistent.
- Trace durable mutations into dependent readers, concurrent writers, and async
  consumers. Establish the violated invariant and trigger before claiming data
  loss or demanding a new transaction/recovery mechanism.
- Check referenced symbols, configuration, routes, assets, and services in their
  effective context. Distinguish missing requirements from inactive optional paths
  and incomplete environment evidence.

For a finding, establish the introduced expectation violation and code evidence.
Keep hypotheses separate when runtime dispatch or environment cannot be verified.
Reuse appropriate existing static/runtime checks instead of replacing uncertainty
with a fabricated conclusion or a new requirement.
