---
name: web-art-direction
description: Choose a visual direction for a new web page or major redesign through three moodboards, approval before implementation and a 35-item rendered review.
license: MIT
metadata:
  author: jinyongp
  category: frontend
---

# Web Art Direction

Use when a new page or major redesign needs a visual direction. Start with
the audience, task, actual content and brand constraints. Use project imagery
for real products and outcomes. Label placeholders and generated imagery as
illustrative.

1. Never use the middle dot (U+00B7) in delivered copy.
2. Never put an uppercase eyebrow label above a section heading.
3. Never italicize one word in the main headline for decoration.
4. Never prefix section headings with decorative sequence numbers.
5. Organize content with whitespace and a grid. Do not box every group
   in a bordered card.
6. Avoid routine `→` or `↗` on links and buttons. Omit formulaic contrast
   slogans such as “Less X. More Y.”
7. Propose **exactly three visually distinct directions**. Show a separate
   moodboard and mobile flow for each. **Wait for user approval** before
   writing page HTML, even for a mockup, or starting implementation.

Show imagery, type, sample copy and palette together at realistic scale.
Hide names and flow notes to compare the boards. Revise any that still share
the same composition and hierarchy, even if colors or first actions differ.

Use the same content, starting knowledge, task and success condition across
three separate static mobile previews at identical viewport dimensions.
Show persistent controls, wrapping, what appears before scrolling, the first
action and where it leads. Check the rules before presenting, including
authored and visible copy. Stop here for a proposal-only request.

After implementing the approved direction, recheck the rules and rendered
copy. Record a verdict for each ID in the [35-item rubric](references/review-rubric.md).
Fix confirmed issues in scope, recheck affected views and interactions and
report missing evidence.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
