---
name: test
description: Assess coverage, suggest cases, or write unit, integration, contract, end-to-end and property-based tests.
license: MIT
metadata:
  author: jinyongp
  category: workflow
---

# Test

Start with the failure and the expected behavior. Reuse existing tests, types
or schema checks if sufficient. A coverage review alone leaves tests unchanged.
For [case suggestions](references/case-ideas.md) alone, give ideas without
running or writing tests.

Derive expectations from the contract or a worked example. Allow equivalent
implementations. If the test and code may share a mistake, check
[independent expectations](references/oracles.md).

Extend the smallest check that exposes the gap. Use another level only for
a distinct failure.

- **Unit.** Exercise a decision through a stable interface. For a limit,
  try the boundary and a neighbor. Assert internal calls only if required.
- **Integration.** Keep the relevant interaction real. For example, check
  persistence through a fresh reader when a write must survive reconnection.
- **Contract.** Check supported consumers against representative data and
  verify the real provider against the same requirements. Identify untested
  versions or sides. Publishing a contract needs separate authorization.
- **End-to-end.** Start at the actual UI or CLI. Wait for an observable result
  with a timeout. Check what the user receives, such as a usable download.
- **Property.** For a rule over many inputs or transitions, generate meaningful
  cases within a budget. Reset state between cases. Shrink failures and retain
  the counterexample, seed and setup for independent replay.

Isolate data and clean up only owned resources, even on failure. Keep live
side effects disabled unless explicitly authorized. Run changed tests. For
regressions, confirm the case fails on the old bug when available and passes
after the fix.
Investigate mismatches before changing expectations. Report any untested
behavior, including gaps from mocks or setup failures.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
