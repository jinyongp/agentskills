---
name: animation-debug
description: Diagnose web or React Native animation defects, measure frame pacing and input delay, or optimize a demonstrated bottleneck.
license: MIT
metadata:
  author: jinyongp
  category: frontend
---

# Animation Debug

Replay the interaction at normal speed. Distinguish input delay, chosen
duration, jumps and missed frames. Diagnosis or measurement alone grants no edits.

Trace who owns position, mounting, and interaction state. On reversal or
cancellation, check for remounts, competing transforms, stale completions, or
state waiting for playback that reduced motion skips. For drags, check gesture
ownership and release velocity. If unclear, try a [diagnostic probe](references/causes.md).

For performance questions, use [profiling](references/profiling.md) to
attribute slow intervals at the actual refresh rate. Repeat with matched
device, build, content, viewport, load and cache state. Report measured values
and variation. A change within noise is inconclusive.

When authorized, fix the demonstrated cause and replay the original sequence
under matching conditions. Preserve access, reduced motion and final state
even on interruption. Remove temporary probes. Report the cause and checks
or the evidence still needed to distinguish likely causes.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
