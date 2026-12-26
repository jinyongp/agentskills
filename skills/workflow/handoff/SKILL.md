---
name: handoff
description: Prepare or resume a task across sessions or agents, carrying decisions and evidence the receiver cannot recover locally.
license: MIT
metadata:
  author: jinyongp
  category: workflow
---

# Handoff

**Prepare.** Give the next concrete action and only the context needed to take it.
Carry decisions and reasons, accepted limits, assumptions and their sources,
blockers, and evidence the receiver cannot recover. Include a failed approach if its observed
cause changes what to try next. Give exact lookups for shared facts. Flag missing
local changes or attachments and how to recover them. Omit credentials.

For changed decisions or possibly stale evidence, read
[current context](references/current-context.md). Keep the handoff inline unless
a file is requested. A handoff grants no permission to send it, launch an agent,
or expand the task.

**Resume.** Check current instructions and workspace against the handoff. Preserve
local edits and resolve material conflicts before dependent work. Reuse checks
only while the tested state still applies. Confirm pending external actions
before retrying. Continue within current authorization.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
