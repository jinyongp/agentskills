# What the script can establish

For an opaque, locally flat surface, estimate an observed background and one ink
color. Compare pixels with mixtures between those colors in both encoded sRGB
and linear light. Accepting either mixture avoids treating ordinary antialiasing
as a color defect solely because its blending space differs.

The foreground core is defined at half the observed color contrast. The helper
measures candidate departures near that core, including the immediately adjacent
pixel ring, and compares them with distant background. It preserves the core and
substantial estimated ink coverage. In projection mode, eligible departures over
the threshold are projected toward the nearer valid mixture. Explicit protection
masks take precedence.

For an intentionally uniform surface, flat mode additionally estimates spatial
ink support from the core and coverage of at least 0.12. It keeps a 1.5-pixel edge
band; outside that support, background departures larger than one RGB RMS unit
are restored to the observed background. This is source-pixel processing, not
replacement typesetting or generated text. Weak marks outside the support can be
removed. These source-pixel thresholds are starting heuristics, not universal
font geometry. Inspect small punctuation, hairlines, and low-contrast details.

This approach handles both pale rims around dark text and dark rims around pale
text. It also measures color deviations, rather than assuming every defect is
white or that a particular paper color is required. It does not infer the intended
spelling, replace fonts, recover missing strokes, or identify a model's internals.

## Ambiguity and limits

- A faint dark blotch on a light background may have the same color as legitimate
  translucent ink. Color alone cannot decide whether to erase it. Projection can
  retain such blotches. Flat mode resolves that ambiguity using the requested
  uniform-surface assumption and spatial support; a faint isolated real mark
  can therefore be removed. Use protection masks or another method when needed.
- The fitted background is flat. Natural paper grain, gradients, reflections,
  patterned labels, multiple ink colors, and photographs need a narrower region
  or a repair method that actually models that surface. A passing heuristic does
  not prove that the surface is semantically uniform.
- Normal antialiasing must not be confused with halos. Resampling kernels and
  sharpening can overshoot ink/background colors too. An observed halo does not
  distinguish model synthesis, internal resizing, export, and later processing.
- Color projection lowers its own departure metric by construction. Confirm
  independent preservation and visual improvement; do not use that score alone
  as evidence of restoration accuracy.

## Known failed validation pattern

The initial implementation preserved the entire first pixel ring and omitted it
from its nearby-departure score. Large visible halos survived while that score
improved. Projection also retained ink-like background fluctuations. The revised
report includes the first ring plus spatial background deviation, and the workflow
requires a visual verdict on the actual residual mottling. Neither decreasing a
metric nor keeping designated protected pixels proves that cleanup is complete.

## Evaluating transfer

Use clean font-rendered controls, injected defects with known clean originals,
and actual generated images. Include light/dark backgrounds and colored inks;
test that clean edges and protected details survive. Compare background error
with the known original in synthetic cases, not only the projection score.

Match source resolution, font size, layout, contrast, and repeated generations
before claiming a color causes more defects. A few unmatched images establish
that a phenomenon can occur, not incidence or a severity ranking. Keep exact
generation prompts and source images for actual reproductions; use independent
synthetic examples for reusable teaching and automated checks.
