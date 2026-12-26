# Attribution

Workflow inspiration: [Q00/ouroboros](https://github.com/Q00/ouroboros/tree/0df5b9893897dc28f1597235e586df60b15f319d/skills),
commit `0df5b9893897dc28f1597235e586df60b15f319d` (MIT). Reinforcement is independently written:
requirement provenance, observable evidence, scoped retries, and resumable context.
No upstream instruction text, scripts, execution engine, or MCP integration is bundled.

2026-10-22: background-result guidance additionally adapts
[seed/SKILL.md](https://github.com/Q00/ouroboros/blob/19e72c7f7cfbaa7e6e7ce5d777f583b3cc9b5cd4/skills/seed/SKILL.md)
and [qa/SKILL.md](https://github.com/Q00/ouroboros/blob/19e72c7f7cfbaa7e6e7ce5d777f583b3cc9b5cd4/skills/qa/SKILL.md),
commit `19e72c7f7cfbaa7e6e7ce5d777f583b3cc9b5cd4` (MIT).
The bundled LICENSE retains Q00's copyright and permission. The adaptation separates
dispatch from actual results without requiring Ouroboros, agents, polling, or fixes.

2026-11-23: project check guidance adapts the capture and maintenance workflow
from Lauren Tan's pstack
[create-verification-skill](https://github.com/cursor/plugins/blob/7a583913eb1b8d1a0ee76753d1a2cf072e7b54f9/pstack/skills/create-verification-skill/SKILL.md)
and [maintain-verification-skill](https://github.com/cursor/plugins/blob/7a583913eb1b8d1a0ee76753d1a2cf072e7b54f9/pstack/skills/maintain-verification-skill/SKILL.md)
(MIT). It uses the target project's verification entry points and its own
authorization scope. The bundled LICENSE retains upstream copyright and permission.

2026-11-23: baseline preservation guidance adapts Lauren Tan's pstack
[visual-parity playbook](https://github.com/cursor/plugins/blob/7a583913eb1b8d1a0ee76753d1a2cf072e7b54f9/pstack/skills/poteto-mode/playbooks/visual-parity.md)
(MIT) and follows the project's capture environment and comparison tolerance.

## Manual QA and change inspection

The original QA checklist instructions were written by jinyongp on 2026-10-15
and distributed under MIT. The public
[Unlearn workflow overview](https://github.com/unlearndev/skills/tree/4fd5a1f491e81a8800722f3f6d95cc992999e358)
informed the choice of task roles. That revision did not declare a license.
No Unlearn instructions, templates, scripts, or assets are included.

The bundled change inspector is reused unchanged from this repository's
MIT-licensed code-review skill. The applicable copyright and permission
notices are retained in LICENSE. No sibling skill is needed at runtime.
