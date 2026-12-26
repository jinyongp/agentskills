---
name: accessibility
description: Implement or review web accessibility for a specific task, component, or standard.
license: MIT
metadata:
  author: jinyongp
  category: frontend
---

# Accessibility

Use the requested standard, defaulting to WCAG 2.2 AA for review. Review alone
returns findings without edits. Check what affects the selected task.

- Prefer native controls or established accessible components. Check the exposed
  name, role, state and relationships. Associate errors with inputs, convey status
  beyond color and give meaningful media text alternatives.
- Try the required actions by keyboard. Follow the widget's focus pattern through
  entry, activation and exit. Keep focus visible and restore it when appropriate.
- For custom semantics or announcements, check the accessibility tree and
  supported assistive technology when available.
- For contrast, enlargement, reflow, target size or widget pattern questions, consult
  [criteria](references/criteria.md). Measure rendered states across relevant
  backgrounds and use unrounded ratios. Check applicable exceptions.

Identify the element, affected action, evidence and applicable criterion. Separate
optional improvements from defects. State what remains untested. A passing scan
cannot establish conformance.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
