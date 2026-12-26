---
name: animation-review
description: Review a web or React Native interaction, audit motion across a project, or suggest where animation would help. No edits.
license: MIT
metadata:
  author: jinyongp
  category: frontend
---

# Animation Review

Stay within the requested flows and leave source unchanged.

For improvement ideas, look for unclear feedback, lost context or confusing
transitions. Prefer an instant update or clearer label when sufficient.
Suggest motion only for a concrete benefit. Keep controls accessible and
offer a reduced-motion alternative.

When reviewing existing motion, check that interruption, cancellation and
reduced motion leave state, focus and controls usable. Check scroll conflicts
and dismissal for gestures. For disputed timing, continuity or platform
behavior, see [review criteria](references/criteria.md).

For a project inventory, use existing search or the Git helper
`python3 <skill-root>/scripts/inventory.py --root <directory>` (Python 3.11+).
Inspect `--mode candidates` and `--mode skipped`. Follow `next_offset` with
`--offset` within a window and `next_scan_offset` with `--scan-offset` across
windows. Check relevant wrappers, skipped files and other languages separately.

Prioritize by user impact and frequency. Give the trigger, location, evidence
and smallest useful change. Separate observations from suggestions and report
coverage gaps. Claims about frame cost require profiling.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
