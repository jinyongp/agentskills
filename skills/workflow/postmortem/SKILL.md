---
name: postmortem
description: Draft, review, or update an incident record from evidence of customer impact, response, recovery, and contributing factors.
license: MIT
metadata:
  author: jinyongp
  category: workflow
---

# Postmortem

Describe what users experienced, where, and when. Cite sources and distinguish
facts, estimates, recollections, and hypotheses. Keep conflicting evidence
visible. Redact secrets and unnecessary personal data. For large logs, filter by
time and event, retrieve relevant pages of up to 6,000 characters, and report
counts, omissions, and cursors where known.

**Timing and impact.** Separate impact onset, detection, mitigation, and verified
recovery. Preserve clock uncertainty, time zones, duration endpoints, measurement
windows, and denominators. Neither a successful command nor silence proves
recovery or rules out data loss.

**Causes and response.** Explain supported mechanisms and what responders knew
then. Avoid blame and causal claims based only on timing. Tie proposed actions to
observed gaps and explain how to verify them. Assignments, dates, and completion
claims need evidence.

Review without edits. On updates, propagate corrections to related durations,
conclusions, and actions. Draft inline unless saving is requested. For a new
record without a project format, adapt [this template](templates/postmortem.md.tmpl).
The fallback path is `docs/postmortems/YYYY-MM-DD-<slug>.md`. Documentation
authorizes no live action, task creation, messaging, or publication.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
