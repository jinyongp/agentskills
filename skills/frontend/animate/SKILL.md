---
name: animate
description: Name or explain a motion effect from a reference, or implement web transitions, gestures, sheets and feedback.
license: MIT
metadata:
  author: jinyongp
  category: frontend
---

# Animate

For an explanation, give the closest term and the visible cue that identifies
it. Separate the effect from its timing. A still image cannot show velocity.
Use the [glossary](references/glossary.md) for ambiguous terms. Stop there
unless the user also asks for implementation.

For web changes, reuse existing components and motion tokens. Keep frequent
actions responsive while motion settles.

- Preserve focus, hit targets, and accessible names throughout. Use accessible
  dialog and menu primitives. Keep actions usable by keyboard and touch without
  requiring hover or dragging.
- On interruption, continue from the current position and relevant velocity.
  Cancel stale callbacks so an old exit cannot remove reopened content.
  State must settle even if playback is cancelled or skipped.
- Honor reduced motion, including changes during playback. Preserve feedback
  and controls when reducing or removing movement.

Check the changed interaction in a browser when available, including reachable
interruptions and reduced motion. Identify what could only be checked in source.

For gestures, sheets, scroll effects, or route and keyboard coordination, see
[interactions](references/interactions.md). For timing or rendering problems,
see [mechanics](references/mechanics.md). For implementation questions about
transitions or exits, use the relevant [CSS](references/css.md) or
[Motion for React](references/motion-react.md) guidance for the installed stack.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
