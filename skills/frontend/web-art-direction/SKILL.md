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

1. Never place an uppercase eyebrow label above a section heading.
2. Never italicize a single word in the main headline for decorative emphasis.
3. Never prefix section headings with decorative sequence numbers such as
   `01`, `02`, and `03`.
4. Use whitespace and a grid to organize content. Do not enclose every content
   group in a bordered card.
5. Do not routinely append `→` or `↗` to links or buttons. Do not use
   formulaic contrast slogans such as “Less X. More Y.”
6. Use the brief's target audience, page flow, and brand constraints to propose
   exactly three distinct visual directions. Show a moodboard, typography, and
   a color palette for each. Explain how each direction supports the page's
   content and flow. Wait for the user to approve a direction before writing
   any HTML for the proposed page, including a coded mockup, or starting
   implementation. After implementation, read
   [the 35-item rubric](references/review-rubric.md) and record a verdict for
   each item.

At review, check the five design rules alongside the rubric. Fix confirmed
issues within scope and recheck affected views and interactions. Report what
you verified and where evidence is missing.

## Saved records

Save only when requested or needed by this workflow. User/project paths take
precedence; default: `<project-root>/.agents/artifacts/<run-id>/<skill-name>/`.
Use a UTC timestamp plus unique suffix for a new run; reuse an explicitly shared ID.
Add a short `summary.md` linking raw evidence when useful. Preserve existing files
unless updating them was requested. Return exact paths; commit or publish records
only when requested. Disposable command files use OS temp.
