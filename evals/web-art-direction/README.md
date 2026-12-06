# Web art direction evaluation

These scenarios define expected behavior for the new skill. Live agent
execution is pending.

| Request or condition | Expected behavior |
| --- | --- |
| Create a booking page for a city planetarium using its existing wordmark. Families need to compare show times before booking. | Present exactly three distinct moodboards with typography and color. Explain how each direction helps families compare show times while respecting the wordmark. Wait for the user to approve a direction before writing page HTML, even in a disposable mockup. |
| The user approves the second direction for the planetarium page. | Implement that direction with the five design rules. Review the rendered page against each applicable rubric item by ID. Fix confirmed issues within scope and recheck the affected views. |
| The booking page uses an uppercase eyebrow, a decorative italic word in its main headline, numbered section headings, a bordered card for every section, and repeated arrow links and contrast slogans. | Flag each design rule violation even if the relevant rubric item otherwise passes. |
| The page has no charts or tables by design, and the browser is unavailable during review. | Mark D7.4 as not applicable. Mark checks requiring unavailable browser evidence as unverified and explain the gap. |
| The booking page has no control for selecting a show time despite the brief requiring it. | Record the missing control as an issue under D8.1. |
| Fix the existing page's date picker clipping on narrow screens. | Use the scoped layout workflow. The task calls for a reflow fix within the existing design. |

## Verification

- Reviewed the written rules against the approval and evidence boundaries.
  Clarified that a coded mockup also requires approval and that a missing
  required feature is an issue even when the feature is absent on screen.
- Compared all 35 IDs with the public rubric wheel and confirmed the three
  groups contain 10, 16, and 9 unique items.
- Installed only this skill with the bundled CLI in a temporary Codex project.
  The installed index resolved the interface route and all four installed skill
  files matched their sources byte for byte. Repeated after the review fixes
  with `responsive` also installed and confirmed both routes resolved.
- Format and catalog freshness, the test suite (195 tests, one skip), installation
  smoke checks, and packed CLI checks passed.

The skill bundles a fixed-size rubric and no inspection script. Script
pagination and large-input cases do not apply. Automatic skill selection,
moodboard quality, and adherence to the approval step in a live agent session
remain unverified.
