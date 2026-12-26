---
name: test-maintenance
description: "Audit or improve redundant, brittle, flaky, or costly tests while preserving the failures they detect."
license: MIT
metadata:
  author: jinyongp
  category: workflow
---

# Test Maintenance

An audit returns findings only. Focus on observed cost or lost confidence.
Keep useful tests unchanged when there is no concrete problem.

- **Overlap.** Compare the triggering conditions, failure, and boundary.
  Tests hitting the same lines may protect different behavior, especially with
  simulated versus real dependencies. Consolidate only when the retained check
  detects the same failure or the requirement has ended.
- **Brittleness.** Check the contract and its consumers before narrowing an
  assertion. Preserve exact details required for compatibility, accessibility,
  behavior, or project policy. Let internal organization vary where it can.
- **Flakiness.** Isolate the cause, such as shared state, clocks, or readiness.
  Fix it without masking failures with sleeps or extra retries.

For each proposed reduction, explain what still catches the fault or why that
protection can go. After authorized changes, run affected checks. If coverage is
in doubt, replay a known fault in isolation. Passing tests alone cannot establish
that the reduced suite still detects it. Claim savings only when measured.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
