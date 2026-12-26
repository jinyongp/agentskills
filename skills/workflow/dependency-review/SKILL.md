---
name: dependency-review
description: Assess adopting or changing a dependency, including compatibility, maintenance, footprint, and relevant advisories. Review only.
license: MIT
metadata:
  author: jinyongp
  category: workflow
---

# Dependency Review

Start with what consumers need. Check whether existing code or platform features
already cover it. Compare the candidate's actual behavior and upkeep with the
simplest viable alternative. Do not install, execute, or update packages for review.

For changed dependencies, check lockfile changes even if declarations stayed
the same. Distinguish requested ranges, resolved versions, and installed state.
For large Git comparisons, see [bounded inspection](references/change-inspection.md).

Check relevant APIs, runtimes, peers, native requirements, install hooks, and
transitive cost. Use primary sources for releases, maintenance, licensing, and
advisories. Infrequent releases alone do not establish abandonment.

Check old and proposed versions separately against affected ranges, features,
and fixes. Report unknown reachability or unavailable advisory coverage.
Recommend a course of action with evidence links and the gaps that could
change the decision. Limit conclusions to the dependencies reviewed.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
