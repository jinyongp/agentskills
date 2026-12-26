---
name: preflight
description: Identify deployment prerequisites and rollout actions implied by a change. Prepare the release without executing it.
license: MIT
metadata:
  author: jinyongp
  category: workflow
---

# Preflight

Trace the selected change to its consumers and target deployment. For large Git
changes, see [bounded inspection](references/change-inspection.md). Preflight
alone authorizes no deployment, provisioning, credential changes, or data writes.

Check what the environment and release automation already provide. A new
configuration key in code may already be set. Separate confirmed work from
facts still needed to assess readiness. If no extra action is needed, say so.

Order only the necessary actions. When versions coexist, check which readers,
writers, workers, schemas, and queued messages must remain compatible before,
during, and after activation. Cite the source and consequence for each dependency.

Identify observable rollout checks and recovery limits. Reverting code may
leave persisted data or external effects in place. Keep readiness conditional
when required evidence is missing.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
