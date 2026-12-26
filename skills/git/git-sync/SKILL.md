---
name: git-sync
description: Fetch, pull, push, or check synchronization for a Git branch.
license: MIT
metadata:
  author: jinyongp
  category: git
---

# Git Sync

Verify direction, branch and actual target. Fetch and push destinations can differ.
Resolve ambiguous upstreams, detached HEAD and multiple push URLs before changing
refs. Never infer upload from “sync” alone. Keep credentials out of reports.
Preserve local work without automatic stashing, commits or resets.

- **Status or fetch.** Label cached comparisons and shallow history. When a
  refresh is authorized, fetch only the relevant remote without pruning. If it fails, stop any
  dependent integration. `git rev-list --left-right --count HEAD...<remote-ref>`
  reports local-only then remote-only counts.
- **Pull.** Defer during unrelated operations. When only behind, default to
  `git merge --ff-only <remote-ref>` if safe. Divergence needs a project policy
  or explicit merge/rebase choice. Rewriting published commits and resolving
  conflicts require authorization.
- **Push.** Check outgoing commits and use an explicit refspec, e.g.
  `git push --no-follow-tags <remote> HEAD:refs/heads/<branch>` for the current
  branch. Change tracking only as requested. On rejection refresh and reassess.
  Force requires explicit authority and a lease pinned to the reviewed remote tip.
  Stop if that tip changed.

Verify the intended refs at the actual destination and preserved work. Report
what moved, remaining divergence and any blockers.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
