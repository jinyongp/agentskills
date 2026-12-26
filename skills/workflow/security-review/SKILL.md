---
name: security-review
description: Review specified code or configuration for security defects. Verify trust boundaries and existing protections before reporting impact.
license: MIT
metadata:
  author: jinyongp
  category: workflow
---

# Security Review

Stay within the named target. Review alone authorizes no edits, credential
access, live probes, or disclosure. Use only authorized, isolated checks.
Keep protections enabled and secret values out of evidence.

**Confirm the boundary.** Identify what users or external systems control and
what the deployed policy permits. Follow the relevant data or operation through
effective checks to its final use. A signed-in user may lack access to a specific
resource or tenant. Check defenses in context before treating a scanner match
or missing local check as a defect.

For uncertain authorization, parsing, file, network, or credential boundaries,
consult [boundary checks](references/attack-path.md).

Report the location, prerequisites, violated rule, reachable impact, and scoped
remedy. Distinguish impact from confidence and new defects from existing ones.
Identify missing evidence or unreviewed areas, even when there are no findings.
If fixes are authorized, preserve legitimate behavior and verify both allowed
and denied cases.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
