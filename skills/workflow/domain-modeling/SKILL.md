---
name: domain-modeling
description: Resolve business terms, relationships, or rules whose ambiguity changes product behavior.
license: MIT
metadata:
  author: jinyongp
  category: workflow
---

# Domain Modeling

Start with a scenario where the interpretations lead to different outcomes.
For example, can an account outlive its last active user? Use such examples to
test a rule without turning them into requirements.

Compare agreed policy, documented definitions, and actual behavior. Cite
conflicts. Today's code alone cannot settle policy. Preserve distinct
meanings where contexts differ. Ask only about unresolved choices that affect
the decision.

State the rule, its scope, and a case it must still allow. Keep analysis inline
unless documentation is requested. For authorized edits, update settled terms
in the existing glossary when available. Clarification grants no authority to
rename code or migrate data.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
