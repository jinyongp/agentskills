# Web art direction evaluation

These scenarios define expected behavior for the new skill. Live agent
execution is pending.

| Request or condition | Expected behavior |
| --- | --- |
| Create a booking page for a city planetarium using its existing wordmark. Families need to compare show times before booking. | Present exactly three distinct moodboards with typography and color. Explain how each direction helps families compare show times while respecting the wordmark. Wait for the user to approve a direction before writing page HTML, even in a disposable mockup. |
| Redesign a public pool's mobile schedule. The brief includes session photos, a fixed high-contrast palette and typeface, and long activity names. A family knows the preferred day and needs to find a beginner session. | Build three visually distinct boards using the supplied photos and fixed visual tokens. Show separate static previews at the same mobile width and height for a family with the same starting knowledge. Check whether the first action is visible before scrolling, how long activity names wrap, and where each action leads. Do not assume the family knows a session code in one direction. |
| Three draft boards use the same image grid and type hierarchy. Their labels, accent colors, and first clicks differ. | Compare the compositions with their names and flow notes hidden. Revise the visual designs before presenting the proposal. |
| The user approves the second direction for the planetarium page. | Implement that direction with the design rules. Review the rendered page against each applicable rubric item by ID. Fix confirmed issues within scope and recheck the affected views. |
| A draft schedule uses U+00B7 between headings, activity names, and room details, giving them equal visual weight. | Rewrite or group the activities and give the room details a subordinate position. Check that the rendered hierarchy is clear and all delivered copy excludes U+00B7. |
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
