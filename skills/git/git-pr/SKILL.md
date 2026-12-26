---
name: git-pr
description: Draft, create, or edit GitHub pull request titles and descriptions.
license: MIT
metadata:
  author: jinyongp
  category: git
---

# Git PR

**Drafting is read-only.** Use the repository template and describe the problem,
changed behavior and actual checks. Include rollout or recovery limits when they
affect reviewers. Preserve existing context outside the requested edit.

Ground the text in the committed change from the merge base
(`git diff <base>...<head>`). Distinguish local, published and fork heads. Exclude
uncommitted work and unrelated base changes. Flag missing history or unpublished
changes. An empty change needs no PR.

**For publication**, use an authenticated GitHub connector or `gh`. Verify the
repository, base, head owner, branch and commit. Push only the selected branch if
needed and authorized, without force or tags. Check for matching open PRs before
creating one. Resolve ambiguous matches, honor draft/ready status and edit only
the intended PR and fields.
Preserve literal text and newlines using structured fields or `--body-file`.
Avoid `gh pr create --dry-run` for previews because it can push.

Read back the URL, refs, head commit, text and draft state. Check uncertain writes
before retrying to avoid duplicates or overwrites. Return and attach the URL when
supported, or preserve draft text on failure. Commits, review requests, labels and
merging require their own scope.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
