---
name: git-branch
description: Inspect or manage local Git branches and linked worktrees, including parallel checkouts and registry maintenance.
license: MIT
metadata:
  author: jinyongp
  category: git
---

# Git Branches and Worktrees

Inspection is read-only. Before changes, check the target ref and path, local
work, active operations and where the branch is checked out. Respect Git
refusals and preserve unrelated work.

For worktree operations, follow [worktrees](references/worktrees.md).
Removing a linked checkout keeps its branch.

## Local branches

- **Create** from the requested base (HEAD for current work). Validate the name
  with `git check-ref-format --branch`. Use `git branch` to stay put or
  `git switch -c` to switch too. Never reset an existing branch to make room.
- **Switch** with `git switch --no-guess` for a local branch. Set tracking only
  for an intended, verified remote branch. Defer during unrelated integration.
- **Rename** with `git branch -m`. Before **deletion**, check unique commits
  against the intended integration target even if `git branch -d` would succeed.
  Forced deletion needs approval covering the branch and lost commits.

Verify the resulting refs and preserved work. Remote changes and history
rewrites require separate authority.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
