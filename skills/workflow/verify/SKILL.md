---
name: verify
description: Run checks, prepare a manual QA checklist, or assess completion and commit readiness from existing evidence.
license: MIT
metadata:
  author: jinyongp
  category: workflow
---

# Verify

A checklist or readiness assessment alone starts no tests. Verification alone
grants no fixes, commits, task updates, live writes or deployment.

- **Run checks.** Start with the existing check most likely to expose the
  failure. Exercise affected callers and run required project checks. If a mock
  replaces the changed boundary, check the real integration safely. Distinguish
  setup failures from defects. For appearance comparisons, use
  [visual parity](references/visual-parity.md).
- **Manual QA.** Give necessary setup and pair each action with a visible
  result, including relevant failure or recovery cases. Use isolated test
  data. Explain how to confirm delayed effects or persistence. Skip manual
  steps that add no evidence. For reusable procedures, see
  [project checks](references/project-checks.md).
- **Readiness.** Compare delivered behavior with the agreed scope using
  existing evidence. For commit readiness, distinguish staged, unstaged and
  untracked work and flag unrelated changes.

Report actual results separately from planned steps, blockers and gaps.
For background jobs or reused results, check [evidence](references/evidence.md).
For large Git comparisons, see [bounded inspection](references/change-inspection.md).

For noisy commands on POSIX with Python 3.11+, the optional runner
`python3 <skill-root>/scripts/run_check.py` supports `run --help` and `log --help`.
Timeout kills the process group (default 300 seconds). Start with `log --log <path>`
and add `--offset <next_offset>` for later pages. Keep secrets out of excerpts.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
