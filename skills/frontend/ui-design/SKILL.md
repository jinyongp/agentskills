---
name: ui-design
description: Design or review web or native interface layout, hierarchy and states. Stress-test content extremes, localization or missing data.
license: MIT
metadata:
  author: jinyongp
  category: frontend
---

# UI Design

Start with the user's task, actual content and existing components, typography
and spacing. For competing page goals, consult [surface priorities](references/purpose.md).

Make the current state, decisive facts and next action easy to find. Keep
labels with values, conditions with claims and actions with their targets.
Preserve equal emphasis for peers and density that supports comparison.
For a specific hierarchy, typography, feedback or layering problem, read the
matching section of [component craft](references/craft.md).

Use verified product claims and assets. Label demo content and simulations.
Controls should perform their stated action or explain why it is unavailable.
Account for reachable failures and recovery within the requested scope.

For stress testing, use existing fixtures or mocks to exercise plausible
content, locales or missing data through the actual data path. Avoid live
writes and artificial markup changes. For unfamiliar combinations, see
[stress cases](references/cases.md). Isolate the smallest input that breaks
access to information or actions.

Try affected actions in the rendered view, including relevant widths and
access needs. Report observed impact and unverified states separately from
aesthetic suggestions. Review or testing alone leaves the interface unchanged.
After an authorized fix, replay the failure and affected adjacent states.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
