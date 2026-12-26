---
name: git-commit
description: Inspect staged changes, stage or unstage work, draft messages, or create and split Git commits.
license: MIT
metadata:
  author: jinyongp
  category: git
---

# Git Commit

Drafts and inspections are read-only. For a requested [staged hygiene
check](references/staged-hygiene.md), inspect the index snapshot. Staging alone
authorizes no commit. Source edits, rewrites, hook or signing bypass, and pushes
require their own authorization.

**Select the changes.** For an unrestricted commit consider tracked and untracked
work. Respect explicit exclusions, paths, hunks and staged-only snapshots. Inspect
the relevant index and working changes, including new files, without exposing
secrets. For large or uncertain state, use the bounded Python 3.11+
[inspector](references/inspection.md). For direct read-only Git queries disable
filesystem monitor hooks with `-c core.fsmonitor=false`.

**Protect unrelated work.** Pause affected commits on incomplete review, secrets,
conflicts, unrelated operations (including bisect) or unintended detached HEAD.
An unborn branch is valid. Group related code, tests and docs. Stage only reviewed
hunks or exact paths (`git --literal-pathspecs add -- <paths>`).
Only force-add appropriate ignored files on explicit request. If excluded work is
staged, [separate it safely](references/scoped-staging.md) and restore it on
success or failure. Stop on unsafe overlap.

**Commit** each independent change only after reviewing its cached diff and
passing `git diff --cached --check` and required project checks. Honor signing, hooks,
template and style. Consult [Conventional Commits](references/conventional-commits.md)
when that convention applies.
Use a quoted `-m` or a message file as needed. On failure preserve work and inspect
hook edits before retrying. Verify commit contents and remaining changes, then
report hashes, checks and any blockers.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
