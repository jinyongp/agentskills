---
name: git-conflict
description: Resolve existing Git merge, rebase, or cherry-pick conflicts and continue when authorized.
license: MIT
metadata:
  author: jinyongp
  category: git
---

# Git Conflict

Identify the operation and unmerged paths from Git status. In linked worktrees
resolve state with `git rev-parse --git-path <state>`. Establish the origin of
orphaned conflicts before continuing. Inspection alone makes no edits.

**Reconcile intent.** Compare the available index stages (`git show :1:<path>`
for base, `:2:` for current, `:3:` for incoming) with callers and tests. During
rebase, current is upstream plus prior replays and incoming is the commit being
replayed. Renames and deletions can leave stages absent. Regenerate derived files
from resolved inputs. Leave incompatible choices unresolved and ask if needed.

**Protect the index.** Stage only resolved paths. Check the cached diff including
automatic merges, run `git diff --cached --check` and relevant tests, and verify
no unmerged entries remain. Preserve unrelated work and pause if continuation
would include unrelated staging.

Stop at validated staging for resolution alone. When authorized, use the matching
`--continue`, reassess later conflicts and verify the final operation state.
Inspect empty commits or hook edits before retrying. Never assume permission to
skip, abort, bypass hooks, discard work or push.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
