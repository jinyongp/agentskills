# Linked worktrees

For small registries, check paths, branches and locks with
`git worktree list --porcelain -z`. For large registries or before removal,
use the bundled Python 3.11+ inspector
`python3 <skill-root>/scripts/inspect_worktrees.py --repo <repository>`.
Add `--mode list` for entries. Follow `--offset <next_offset>` for required pages.
Incomplete inspection cannot establish safety.

**Create** at an unused absolute path from the requested base. Use a valid new
branch, a branch free in all worktrees, or detached HEAD when requested.
Do not copy local changes, install dependencies or publish unasked.

**Before removal**, inspect only the requested linked checkout. Use
`--mode state --path <absolute-path>` for staged, unstaged and untracked work
and active operations including bisect. If ignored files exist, inspect them
with `--mode ignored` and the same path, even when Git reports clean. Check
locks and running jobs. Preserve local data and active state. Force or loss
requires explicit approval covering the target and what would be lost.
Run `git worktree remove <path>` from another worktree. Keep the main
checkout and branch.

**Maintain** only the requested registrations. Verify paths, branches and
locks after changes.

- Lock or unlock the exact registered path and preserve the lock's purpose.
- For `git worktree move <old-path> <new-path>`, verify both registrations.
  Main checkouts and worktrees containing submodules need another approach.
- Identify the relocated checkout before `git worktree repair <path>`.
- Before pruning, run `git worktree prune --dry-run --verbose`. Prune has no
  per-path filter. Every affected registration must fit the requested cleanup.
  Missing storage may be temporary. Preserve locks and data still needed elsewhere.
- Never bypass a refusal by deleting files, unlocking or editing Git metadata.

See the [Git worktree documentation](https://git-scm.com/docs/git-worktree).
