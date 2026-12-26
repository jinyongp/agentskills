---
name: image-artifact-repair
description: Detect or repair halos and blotches around raster lettering on a locally uniform background with the bundled pixel-processing script.
license: MIT
metadata:
  author: jinyongp
  category: workflow
---

# Image Artifact Repair

Use a single-frame 8-bit RGB/RGBA image. Run the bundled script with uv or
Python 3.11+ with NumPy, Pillow and SciPy installed.

Inspect the original at native and intended display sizes. Select a locally
uniform, opaque region with one ink color. Narrow the region around texture,
gradients or other inks. Masks limit edits but do not change color estimation.
For region coordinates, masks, limits or errors, see
[references/usage.md](references/usage.md).

```bash
uv run "<skill-root>/scripts/artifacts.py" inspect input.png --out-dir inspection
```

Check `candidates.png` against the source. The default projection corrects color
departures but can leave ink-like blotches. For an intentionally uniform surface,
use `--method flat` for both inspection and repair. Protect faint real details it
might erase. For ambiguous residuals or method choices, see
[references/method.md](references/method.md). A `not_applicable` result means
the surface could not be assessed.

Only for requested repairs, run `repair` with the same source and settings in a
new output directory. Preserve the original lettering, antialiasing, protected
areas, alpha and pixels outside the region. Check `comparison.png`, the mask and
`corrected.png` at both sizes, especially thin strokes, punctuation, the first
pixel ring and background uniformity. A lower score alone cannot establish
cleanup. If detail worsens, restart from the original with tighter protection
or less correction. Return exact paths, settings and any visible defects.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
