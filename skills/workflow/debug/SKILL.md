---
name: debug
description: Diagnose a reported bug, failing command or CI check. Fix the cause when authorized and verify the affected behavior.
license: MIT
metadata:
  author: jinyongp
  category: workflow
---

# Debug

When feasible, reproduce the symptom with the original inputs or the smallest case
that still shows it. A successful exit alone may miss the failure. Use isolated
data and keep credentials out of shared evidence.

Trace the relevant inputs, state and callers. Distinguish defects from setup
or infrastructure failures. If two fixes based on the same assumption fail
the same check, test that assumption directly before relying on it again.

Fix the demonstrated cause only when authorized. Preserve user changes and
safety checks. Rerun the original case and affected checks. Add regression
coverage if a meaningful failure would otherwise go unnoticed. Separate the
confirmed cause from any remaining hypotheses or reproduction gaps.

**For CI failures**, match the repository, revision, run attempt and job.
Separate local results from remote status. A missing runner, permission or
approval calls for a recovery action. Keep checks and permissions intact.
For GitHub, use [check and log retrieval](references/github.md) to gather evidence and
[workflow safety](references/actions.md) when editing Actions. Push, rerun or
reply only within authorization. Confirm the resulting head and attempt.
Only a successful check on the intended revision counts as passed.

For noisy commands on POSIX with Python 3.11+, the optional runner
`python3 <skill-root>/scripts/reproduce.py` supports `run --help` and `log --help`.
Timeout kills the process group (default 300 seconds). Start with `log --log <path>`
and add `--offset <next_offset>` for later pages.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
