---
name: responsive
description: Review or fix web layout across widths and zoom levels, including mobile browser and PWA touch, scrolling, viewport and keyboard behavior.
license: MIT
metadata:
  author: jinyongp
  category: frontend
---

# Responsive

Reproduce the issue with the affected content, container and browser state.
Review or diagnosis alone grants no edits. Reuse existing sizing and input
handling. Keep essential text, focus, reading order and actions accessible.

For reflow, trace overflow to the element that cannot shrink or wrap. Local
scrolling can preserve a table or diagram. Add a breakpoint only where the
content requires it. Check both sides of changed breakpoints and enlarged text.

For mobile browser issues, see [platform behavior](references/platform.md).
Detect input capabilities independently of width. Keep actions usable without
hover or dragging. Scope gesture handling to its owner and preserve cancellation,
scrolling, zoom and browser navigation. Check actual visible space as browser
chrome and keyboards change before adding insets or offsets.

Replay the affected action on a supported device when platform behavior matters.
Identify the element, user impact and any gaps in rendered or device checks.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
