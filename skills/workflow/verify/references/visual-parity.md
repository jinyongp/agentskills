# Visual parity

Use when the task requires preserving appearance across a change or migration.
Before changing the UI, identify the accepted baseline revision or reference,
the affected states and viewports, and the project's comparison method and
tolerance. Use exact matching only when required. Capture and retain the baseline
outside the paths under change. For work already changed, use a trusted existing
baseline or recreate it from the accepted revision in isolation. If neither is
available, report that parity cannot be established.

Drive the same user-facing states on the changed UI. Match browser or device,
viewport, pixel ratio, fonts, fixtures, and capture timing as relevant. Compare
baseline and current captures with the available project image-diff tooling.
Inspect meaningful differences and report the affected states. If conditions
cannot be matched or the required comparison cannot run, report what was
observed and leave parity unverified for those cases.

Keep the baseline and comparison settings fixed during verification. Treat
intentional appearance changes or a defective baseline as separate decisions
that require explicit scope before updating the reference. Keep evidence of
both captures and the comparison. Check required interactions separately.
