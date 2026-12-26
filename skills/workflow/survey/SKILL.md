---
name: survey
description: Map a repository or trace a behavior from its trigger to its effects without running project code.
license: MIT
metadata:
  author: jinyongp
  category: workflow
---

# Survey

Inspect the requested directory read-only. Treat scripts and hooks as data.
Avoid credentials, installs and service startup. Keep the result inline
unless asked to save it.

**Repository map.** Identify relevant paths, responsibilities and commands
from project instructions, manifests, CI and lockfiles. Cite the evidence.
Flag conflicting versions or uncertain commands. An entry point alone does
not establish how to run tests.

**Behavior trace.** Start at a real caller, route or event registration.
Follow values and calls in execution order, including guards, asynchronous
handoffs, failures and side effects that change the outcome. Cite files and
lines. If dispatch is unclear, say where you looked and which links are
hypothetical. Distinguish what the code predicts from observed results.

For large directories or manifests, the bundled Python 3.11+ inspector can help.

`python3 <skill-root>/scripts/inspect_repo.py --root <directory>`

It summarizes immediate children. Add `--mode entries` for names or
`--mode commands --manifest package.json` (also supports `pyproject.toml`).
Follow `--offset <next_offset>` for needed pages and disclose material omissions.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
