---
name: git-ignore
description: Create, diagnose, or simplify Git ignore rules while preserving required files and exceptions.
license: MIT
metadata:
  author: jinyongp
  category: git
---

# Git Ignore

**Choose the narrowest effective rule.** Check existing matches and tracking
(`git ls-files -- <paths>`). Use `.gitignore` for shared policy,
`git rev-parse --git-path info/exclude` for personal rules in one repository,
and `core.excludesFile` only for requested cross-project changes. Review is
read-only. Ignore changes neither untrack files nor remove exposed secrets.
Report tracked conflicts without deleting files or changing the index.

- Use `build/` when that directory is disposable throughout a tree and `/build/`
  for just the direct child. Interior slashes anchor patterns relative to the
  ignore file. Check same-name sources, fixtures, templates and required artifacts
  before widening a rule.
- Deeper ignore files override ancestors. Within one level the last match wins.
  Keep parents traversable for `!` exceptions. Preserve order and escaping.
  Remove duplicates only when scope and intervening exceptions allow it.

Verify ignored and retained paths, including nested names and exceptions, with
`git check-ignore -v -n -- <paths>`. A matching `!` means inclusion. Use
`--no-index` for hypothetical matches on tracked paths. Compare behavior before
and after cleanup. For edge cases see the [ignore](https://git-scm.com/docs/gitignore)
and [check-ignore](https://git-scm.com/docs/git-check-ignore) manuals.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
