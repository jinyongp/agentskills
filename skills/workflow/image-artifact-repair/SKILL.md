---
name: image-artifact-repair
description: "Detect and reduce text-edge halos and color blotches on locally uniform raster backgrounds using bundled scripts. Use for image post-processing; preserve lettering and inspect ambiguous texture instead of smoothing it automatically."
license: MIT
compatibility: "Python 3.11+ with NumPy, Pillow, and SciPy, or uv for the bundled script's inline dependencies. Processes single-frame 8-bit RGB/RGBA images locally; no image-generation API required."
metadata:
  author: jinyongp
  category: workflow
---

# Image Artifact Repair

Detect and reduce halos and color blotches around lettering without replacing
the text, flattening an entire photograph, or regenerating the image.

## Core rules

- **Local surface first.** The script models one ink color on a locally uniform,
  opaque surface. `projection` corrects color departures; `flat` restores an
  intentionally uniform background, including ink-like mottling. Use `flat` only
  when uniformity is intended; it can erase faint isolated details. Texture,
  gradients, reflections, and multiple inks need another region or method.
  Masks restrict edits, not color estimation.
- **Candidates, not verdicts.** Compare pixels near lettering with distant
  background and legitimate ink/background mixtures. Bright and dark halos both
  matter; a fixed brightness cutoff misses inverted and colored cases. Scores
  are descriptive RGB departures, not defect probabilities or quality ratings.
- **Preserve the original.** Inspection permits analysis and sidecars, not repair.
  Requested repair writes a new copy. Keep glyph cores, substantial antialiasing,
  protected areas, alpha, and pixels outside the region. Adjacent background
  pixels can contain the strongest halos; do not exempt that ring wholesale.
  Never replace lettering with new typesetting as the default remedy.

## Workflow

1. View the source at native size and its intended display size. Obtain the actual
   file; a screenshot or resized preview cannot establish original-pixel defects.
2. Run the bundled helper, without reading its source by default:

   ```bash
   uv run scripts/artifacts.py inspect input.png --out-dir inspection
   ```

   Resolve the script relative to this skill. With dependencies already installed,
   `python scripts/artifacts.py` works too. Read [references/usage.md](references/usage.md)
   for ROI coordinates, masks, explicit colors, limits, or failed applicability.
3. Inspect `candidates.png` over the source. `not_applicable` means the model could
   not be used, not that the image is clean. Narrow the region or report the
   unsupported surface; do not weaken checks until a photograph passes.
4. When repair is requested, run `repair` with the same source, region, and method
   into a different new directory. For a requested clean, uniform surface, select
   `--method flat` during inspection and repair. Projection alone leaves ink-like
   blotches; flat restoration uses spatial ink support and background replacement.
   Read [references/method.md](references/method.md) before interpreting those
   residuals, comparing colors, or choosing a more aggressive method.
5. View `comparison.png` (original left, repaired right), corrected output, and
   mask. Verify natural edges, thin strokes, punctuation, color, and surface
   continuity at both sizes. Include the first pixel ring and background spread,
   not only color-mixture scores. Visible residual mottling remains unresolved
   even if metrics improve; do not report a successful cleanup on that basis.
   If details worsen, use the original and narrow protection/region or reduce
   strength; do not stack repeated passes to chase a zero score.

## Deliver

Return exact source/output paths, selected region and settings, observed changes,
preservation checks, and unresolved defects. Distinguish measured reduction from
visual judgment and unverified causes. Summaries stay within 4,000 characters;
full-resolution masks and the complete report retain the inspection detail.

## Saved records

Save only when requested or needed by this workflow. User/project paths take
precedence; default: `<project-root>/.agents/artifacts/<run-id>/<skill-name>/`.
Use a UTC timestamp plus unique suffix for a new run; reuse an explicitly shared ID.
Add a short `summary.md` linking raw evidence when useful. Preserve existing files
unless updating them was requested. Return exact paths; commit or publish records
only when requested. Disposable command files use OS temp.
