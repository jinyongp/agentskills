# Running the local helper

Resolve `scripts/artifacts.py` against this skill's installed directory. `uv run`
uses its inline NumPy, Pillow, and SciPy dependencies. An existing Python 3.11+
environment containing those packages can run it directly. Dependency resolution
may need a network connection; processing itself makes no network or model calls.

```bash
uv run scripts/artifacts.py inspect input.png --out-dir inspection
uv run scripts/artifacts.py repair input.png --out-dir repaired
```

Both commands require a new output directory and preserve the source. Inspection
writes `report.json` and `candidates.png`; repair adds `corrected.png` and
`comparison.png`. The comparison shows the selected region before/after, left/right,
at source resolution. Masks match the full image. Existing files are never replaced.

## Choose the method

`--method projection` is the default local color-departure correction. It does
not identify blotches whose colors also resemble legitimate faint ink.

For a requested uniform background, use `--method flat` in both inspection and
repair. It preserves substantial ink coverage, retains a narrow antialiased edge
band, and restores the remaining background to the observed surface color.
Rounding-sized departures up to one RGB RMS unit are retained. It can erase faint
isolated strokes or marks outside that support; protect meaningful weak details
with a mask. Do not apply flat restoration to intended grain, shading, or patterns.
Its applicability check tolerates weak surface variation because removing that
variation is its explicit purpose, not because the image was proved defect-free.

Reports include the immediately adjacent pixel ring and spatial background spread.
The background spread uses source-defined sample positions for before/after;
the post-repair mask does not move to hide changed or remaining artifacts.

## Select a surface

`--roi X Y WIDTH HEIGHT` uses integer pixels in the displayed, EXIF-oriented image.
Automatic colors come from the selected region, not a remote palette or requested
generation prompt. When observation supports more accurate colors, specify
`--background '#E4E8ED' --ink '#303A4A'`; quote `#` in shell commands.

`--edit-mask allowed.png` allows edits only at pixels brighter than 127.
`--protect-mask lettering.png` protects pixels brighter than 127. Protection wins.
Masks must match the displayed image dimensions. They do not exclude pixels from
the color model: select a homogeneous ROI before restricting edits with masks.

`--threshold 4` is the default departure in encoded RGB RMS units, not a universal
visual threshold. `--radius 12` bounds distance from dark or light foreground;
allowed range is 2–32 source pixels. In flat mode, radius still controls edge
projection and background-color sampling; background restoration covers eligible
pixels throughout the ROI. `--strength 0.5` applies half the proposed
correction; the default is 1. Settings are starting values, not quality guarantees.

## Limits and failures

- Accepts single-frame 8-bit RGB/RGBA images up to 16,777,216 pixels. An ROI may
  contain at most 4,194,304 pixels. Selected pixels must be opaque; alpha elsewhere
  is preserved. Convert unsupported image types separately only when authorized.
- EXIF orientation is applied. Output PNG uses displayed dimensions and preserves
  the input ICC profile when present. Metrics use decoded RGB, not calibrated
  color differences; judge tagged images in a color-managed viewer.
- Exit 0: completed inspection/repair, with or without candidates. Exit 2:
  `not_applicable`, with no output writes. Exit 1: argument, input, or output error.
  A write failure can leave a reported partial output directory; inspect it and
  choose a new destination for a retry. Existing directories are never reused.
- The default JSON summary is at most 4,000 characters, with exact paths. If
  details do not fit, it points to the full report; candidate detail is retained
  in the full-resolution mask. Paths over 500 characters are rejected explicitly.
  There is no truncated candidate list or hidden pagination.
- No contrast, too little blank background, varied surfaces, excessive foreground
  coverage, or multiple ink colors can make the model inapplicable. Do not call
  that a clean image or claim all kinds of blotches are supported.
