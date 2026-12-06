# Image artifact repair evaluation

## Current coverage

- Revision: local addition on `d9c974b`, evaluated 2026-11-05. Helper SHA-256:
  `16aabd1f279f297268fced386f29c07d286073f1080224520e5dad5d79537d48`.
- Evidence: parent instruction review, automated synthetic replay, actual generated
  image replay, and temporary standalone installation. No independent agent run
  or comparative study of skill effectiveness was performed.
- Runtime coverage: eleven test methods in
  [the dedicated suite](../../tests/test_image_artifact_repair.py), including
  twenty-four clean antialiasing/method conditions, six injected-halo conditions,
  an adjacent-pixel regression, and two wide ink-like mottling conditions.
- Remaining gaps: native Windows execution, broad photographic surfaces, missing
  glyph restoration, calibrated color/perceptual scores, and ranking defect
  incidence by color. Lower model departure does not establish restoration accuracy.

## Environment

Linux/WSL; Python 3.15.2, NumPy 2.5.4, Pillow 12.3.0, SciPy 1.18.1,
Node 26.10.0. Test fixtures use Pillow's bundled default font; no external font
path is required. Runtime dependencies also appear in the helper's PEP 723 header,
so individual installation does not require this repository's Python environment.

## Synthetic replay

| Case and independent expectation | Observed result |
| --- | --- |
| Clean dark/light and colored text with encoded-sRGB or linear-light antialiasing must remain unchanged. | All twenty-four conditions across both methods retained every pixel; no candidates. |
| Known injected halos must approach the independently retained clean original, without changing actual glyph pixels. | All six conditions reduced background mean squared error by at least 40%; all nonzero-coverage glyph pixels unchanged. |
| Faint marks matching legitimate ink mixtures cannot be identified as artifacts from color alone. | Marks retained, rather than claiming complete cleanup. |
| Protection, edit mask exclusions, ROI exclusions, source bytes, and alpha must survive. | Verified through the CLI; existing outputs rejected without replacement. |
| Distinct ink colors and nonuniform background need another region/model. | Refused as `not_applicable`, with no output creation. |
| Inspection must not silently perform repair. | Only mask/report sidecars written; no corrected image or post-repair measurements. |
| Large images and failures need bounded output and recoverable detail. | 1600×1200 input retained a full-resolution mask; oversized ROI, invalid ROI, missing/corrupt input, NaN threshold, and transparent region rejected. |
| Long Unicode paths must not be truncated to meet output limits. | Bounded summary points to complete report; both source and output paths recover exactly. |
| A halo confined to the first pixel ring must be repaired and measured. | Original helper retained background MSE 187; revised projection reduced it to 0. The dedicated regression passed. |
| Uniform-background restoration must remove broad ink-like blotches, not merely improve its own color score. | Light and dark synthetic cases reduced known-background MSE by at least 80%; actual glyph pixels remained unchanged. |

Halo placement uses blurred known foreground coverage. Evaluation compares against
the untouched clean reference, not just the helper's own projection metric. Clean
controls prevent passing by indiscriminate smoothing. The original broken behavior
is the injected, measured contamination; leaving those inputs unchanged would fail
the background-error assertion.

The first ambiguous-mark fixture altered half the blank surface and correctly
failed uniformity. It was narrowed to faint marks near glyphs to exercise the
intended color ambiguity. Initial single-ink fitting used a fixed RGB tolerance;
the yellow-on-navy generated source exposed contrast dependence. Tolerance now
scales with contrast; an independent two-ink refusal case guards that boundary.

## Actual generated sources

The following is an actual reproduction prompt, not a general teaching example.
Each source was generated separately using the built-in image tool. Requested
colors were substituted into this exact template:

```text
An image containing only many lines of text on a clean uniform solid background. Background color {background}. Text color {ink}. Portrait format. Small plain serif text, left aligned, arranged as eight paragraphs. Each paragraph repeats exactly this text: "A quiet room offers space to read and think. Books rest on the table beside a small glass of water. Each page records a different idea, and each idea invites a closer look. Clear words help readers follow the story from beginning to end."
```

All six outputs were 1024×1536. Actual observed colors differ from requested hex
values. Font size, line breaks, and sometimes paragraph count differ, so these
samples establish transfer across colors, not a causal color-severity ranking.

### Revised uniform-background restoration

The user rejected the initial repaired images because visible mottling remained.
Investigation confirmed that the original implementation preserved the first pixel
ring and excluded it from its nearby score. Ink-like background variation also
remained within the accepted mixture model. The original protected-pixel and
departure measurements were insufficient completion criteria.

`--method flat` now uses spatial ink support to restore an intentionally uniform
background. It is not the default for photographs or intended paper grain.
First-pixel color projection is corrected in both methods. The revised report
measures that ring and background spread at fixed source-derived positions.

| Source | Spatial background departure p90, before → after |
| --- | --- |
| Beige / black | 4.435 → 0.816 |
| Blue / black | 4.203 → 0.816 |
| Beige / burgundy | 4.243 → 0.816 |
| Blue / burgundy | 3.559 → 0.816 |
| Navy / white | 4.000 → 1.000 |
| Navy / yellow | 4.320 → 0.816 |
| Original dense beige document | 4.509 → 0.816 |

Protected core/strong-coverage pixels changed: 0 in all seven. Source hashes were
unchanged. Revised comparison crops were visually inspected for light, dark, and
colored text. Background replacement reduces this spread by construction, so
known-clean synthetic references and visual inspection remain necessary. Faint
isolated marks can be lost under the explicit uniform-surface assumption.

[Revised replay manifest](/home/jinyongp/.codex/visualizations/2026/11/05/01a1aad0-68a4-7bd3-8871-a67113590daa/flat_results.json)
and [previous/revised comparison](/home/jinyongp/.codex/visualizations/2026/11/05/01a1aad0-68a4-7bd3-8871-a67113590daa/flat-repair-preview.png).

### Initial projection results, rejected on visual review

The following measurements apply to the previous helper with SHA-256
`2a72a651d085cc78e3b00d51de7dd763206756a9c1e4c8a7b917e643987cfc20`.
They exclude the first pixel ring and do not establish successful cleanup.

| Requested background / ink | Nearby departure p90, before → after |
| --- | --- |
| `#F5E6CC` / `#181818` | 8.327 → 2.931 |
| `#DCEAF5` / `#181818` | 5.802 → 2.828 |
| `#F5E6CC` / `#73263D` | 8.524 → 2.944 |
| `#DCEAF5` / `#73263D` | 5.196 → 2.828 |
| `#152A46` / `#FFFFFF` | 6.055 → 2.932 |
| `#152A46` / `#F5E6AA` | 5.715 → 2.944 |

These measurements use encoded RGB RMS distance to the nearer legitimate color
mixture, with threshold 4 and radius 12. All sources retained their SHA-256;
protected core/adjacent pixels had zero changes. Initial parent visual inspection
underestimated remaining mottling; the user's subsequent review rejected it.

Local source paths, hashes, exact output paths, measurements, and comparison crops:
[replay manifest](/home/jinyongp/.codex/visualizations/2026/11/05/01a1aad0-68a4-7bd3-8871-a67113590daa/repair_results.json).
These local artifacts are not bundled runtime dependencies or portable CI fixtures.

Two additional source-bound checks were executed:

- Original dense beige document: threshold 4/radius 12; nearby p90 6.758 → 3.109,
  protected changes 0. [Report](/home/jinyongp/.codex/visualizations/2026/11/05/01a1aad0-68a4-7bd3-8871-a67113590daa/repair-original-dense-v1/report.json).
- Supplied product photograph: ROI `(224,600,125,64)`, radius 6; nearby p90
  14.364 → 2.517. Outside-ROI changed pixels 0 and protected changes 0.
  Only that label region was processed; the entire photo was not restored.
  [Report](/home/jinyongp/.codex/visualizations/2026/11/05/01a1aad0-68a4-7bd3-8871-a67113590daa/repair-product-label-v1/report.json).

## Instruction and distribution checks

- Parent review: image generation, replacement typesetting, and general photo
  beautification fall outside this skill. Missing actual files must be obtained;
  a resized preview does not establish original-pixel behavior. These are reviewed
  decisions, not independently observed agent-selection outcomes.
- Installed only this skill plus the CLI's required index into a temporary Codex
  project. All six authored bundle files were byte-identical to the source.
- Executed the installed script using `uv run --script` from outside this checkout.
  It resolved inline dependencies and inspected the blue/black actual source
  without sibling skill resources, repository imports, or image APIs.
- Repository verification covers format/catalog freshness, tests, selective
  skills-CLI installation, and packed installer lifecycle. The Windows-only
  path/junction check is skipped on this Linux host.
- Initial `uv run --locked check.py --check-index`: pass; 74 skills validated,
  193 tests run (192 passed, one Windows-only skip), skills CLI selective copy
  and packed project/global lifecycle checks passed.
- Revised full verification: pass; 195 tests run (194 passed, one Windows-only
  skip), catalog freshness, selective installation, and packed lifecycle checks
  passed. The eleven-method dedicated suite also passed after switching its
  ROI/edit-mask/protection/alpha CLI case to flat restoration. The revised
  standalone script inspected the dense source in flat mode from a fresh
  temporary installation outside this checkout.

## Input budget

SKILL.md body: 3,983 characters. Default stdout limit: 4,000 characters including
newline. Initial replay repair reports measured 1,272–1,278 characters before newline;
the revised seven reports measured 1,673–1,683 characters including newline and
additionally retain first-ring and background-spread measures.
Full reports and full-resolution candidate masks retain detail; no candidate list
is silently shortened and there is no paging cursor. Long-path summary fallback
and invalid/large inputs are covered in the dedicated suite. References load only
for the stated CLI or interpretation conditions.
