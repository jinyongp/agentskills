---
name: spec-generator
description: Turn ideas or notes into a product specification when behavior, scope, roles, or acceptance criteria still need definition.
license: MIT
metadata:
  author: jinyongp
  category: workflow
---

# Spec Generator

Describe who can do what, under which conditions, and what observable result
means success. Use concrete examples for acceptance, including consequential
rejections or recovery. Cover background or API behavior where relevant without
assuming every feature needs a screen.

Preserve agreed scope and exclusions. Separate requirements from suggested
defaults and unresolved choices. Clarify gaps that change access, data lifecycle,
external effects, or acceptance. A sketch or current implementation alone cannot
settle product policy.

For a feature inventory or conflicting documents, read
[feature flows](references/feature-flows.md). Draft inline unless asked to save
or update a specification. Leave implementation decisions, scheduling, and
publication outside the task unless requested.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
