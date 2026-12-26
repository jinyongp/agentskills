---
name: prototype
description: Build an isolated interactive prototype to compare UI directions or settle a business rule or state transition.
license: MIT
metadata:
  author: jinyongp
  category: frontend
---

# Prototype

Build the smallest runnable example that answers the question across the
requested flow. Reuse an existing preview, story or sandbox. Label simulated
data and integrations. Keep the demo isolated from production and live writes.

- **UI choice.** Compare the same task, content and relevant states at realistic
  sizes. Vary what affects the decision. Keep controls operable by keyboard and
  respect reduced motion. For switching or promoting variants, see
  [comparison](references/comparison.md).
- **Rule or state.** Expose actions and resulting states with a reset. Use
  [logic scenarios](references/logic.md) for disputed or invalid transitions.
  A simulation cannot verify real persistence or concurrency.

Exercise the decision, share the preview location and explain what remains
unresolved. Integrate only when authorized. Honor an existing or delegated
choice, keep preview dependencies out of production and verify the integrated
flow. Remove only disposable wiring created for this task.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
