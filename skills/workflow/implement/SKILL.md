---
name: implement
description: Make an authorized feature, fix or refactor using the project's existing code and tools.
license: MIT
metadata:
  author: jinyongp
  category: workflow
---

# Implement

Check the requested behavior against its current owner, callers and tests.
If the goal is already met, show the evidence and leave the code alone.
Ask only about unresolved choices that materially change the result or risk.

Change the smallest coherent part that delivers the whole outcome, including
relevant failures. Reuse existing patterns and dependencies. Add a layer only
if it owns a real responsibility or removes concrete maintenance work.
Keep unrelated edits, useful comments, directives and license notices intact.

Preserve access checks, data integrity and public contracts. Before moving or
removing code, check who still uses it and who will own cleanup and errors.
Update affected consumers and docs.

Verify the changed path and any behavior at risk with existing checks first.
Add a test for a meaningful uncovered failure. For fixes, retry the original
case. For refactors, compare behavior before and after. Report the result and
any unverified part. Commits, publishing and deployment need their own scope.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
