---
name: retro
description: Review a work session for observed friction and propose proportionate improvements. Apply changes only when authorized.
license: MIT
metadata:
  author: jinyongp
  category: workflow
---

# Retro

Use the named session or the current one. Connect each proposal to an observed
event, its cost and a way to tell whether the change helps. Check relevant log
excerpts without exposing secrets. Separate recurring problems from isolated
failures and estimates from measured impact. No finding is a valid result.

Reuse existing mechanisms. A missed check may need wiring, a repeated lookup
may need a pointer, and conflicting rules may need one owner. Preserve accepted
tradeoffs. One session rarely justifies a permanent rule, and non-use alone
cannot show that a safeguard is redundant.

Propose changes unless authorized to apply them. For a new or repaired check,
replay a known failure and a valid case where possible. Confirm the check catches
the intended problem and report any evidence you could not verify.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
