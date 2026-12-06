---
name: web-art-direction
description: "Direct the visual design of a new web page or major redesign. Propose three brief-led moodboard directions, get approval before implementation, then review the rendered result against a 35-item rubric."
license: MIT
metadata:
  author: jinyongp
  category: frontend
---

# Web Art Direction

Use this workflow for a new web page or a major redesign that needs a visual
direction. Apply the design rules to the surfaces in scope and respect the
project's brand assets and functional requirements. For a request limited to
design directions, stop after the proposal.

## Rules

1. **Never use the middle dot (U+00B7) in delivered copy.** Repeating the same
   separator flattens the hierarchy between headings, labels, and details.
   Use grouping, spacing, or explicit wording to show what belongs together.
2. Never place an uppercase eyebrow label above a section heading.
3. Never italicize a single word in the main headline for decorative emphasis.
4. Never prefix section headings with decorative sequence numbers such as
   `01`, `02`, and `03`.
5. Use whitespace and a grid to organize content. Do not enclose every content
   group in a bordered card.
6. Do not routinely append `→` or `↗` to links or buttons. Do not use
   formulaic contrast slogans such as “Less X. More Y.”
7. Use the brief's target audience, page flow, and brand constraints to propose
   exactly three visually distinct directions. Show a separate moodboard and
   mobile flow for each. Compare the same content and key task across the
   directions. Wait for the user to approve a direction before writing
   any HTML for the proposed page, including a coded mockup, or starting
   implementation. After implementation, read
   [the 35-item rubric](references/review-rubric.md) and record a verdict for
   each item.

## Build and check the proposal

For an existing product, start with its actual content, usable assets,
typography, and colors. For a new product, use the brief and available material
as your baseline. Tie each proposed departure to a user task, language need,
or explicit design goal. Describe visual traits directly, such as the reading
order, spacing, or color roles. Avoid another brand as visual shorthand.
Use available project imagery for real products and outcomes. Label placeholders
and generated images as illustrative.

Build each moodboard as a visual composition. Show how imagery, sample text,
and palette work together at the intended scale and density. Use image framing,
relative scale, placement, and whitespace to demonstrate the hierarchy. Compare
the boards with their direction names and flow notes hidden. If two still use
the same composition and hierarchy, revise them before presenting. A different
first click alone does not create a visual direction. Shared colors and type
can work across all three when the compositions differ.

Before comparing mobile flows, fix the user's starting knowledge, task, and
success condition. Use the same scenario and viewport width and height for all
three. Show separate static first-screen previews at that size with realistic
copy and persistent controls. Verify what is visible before scrolling, where
the first action sits, how text wraps, and what the action opens. Check imagery
and color roles in context.

Check authored copy and rendered text for the middle dot before presenting
and after implementation. Check the other design rules alongside the rubric.
Fix confirmed issues within scope and recheck affected views and interactions.
Report what you verified and where evidence is missing.

## Saved records

Save only when requested or needed by this workflow. User/project paths take
precedence; default: `<project-root>/.agents/artifacts/<run-id>/<skill-name>/`.
Use a UTC timestamp plus unique suffix for a new run; reuse an explicitly shared ID.
Add a short `summary.md` linking raw evidence when useful. Preserve existing files
unless updating them was requested. Return exact paths; commit or publish records
only when requested. Disposable command files use OS temp.
