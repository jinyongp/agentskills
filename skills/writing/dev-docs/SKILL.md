---
name: dev-docs
description: Write, edit, or review package READMEs, developer guides, API references, and examples.
license: MIT
metadata:
  author: jinyongp
  category: writing
---

# Developer documentation

Address the reader's task for the specified product version. Scope changes
to the requested document. Review alone returns findings. Changing product
behavior or publishing requires separate authorization.

For a package README, keep one consumer path together from purpose and
installation through first use and a recognizable result. Separate
contributor setup and alternative paths.

Keep prerequisites and cautions before the step they affect. Show consistent
inputs, public calls, and recognizable results. Preserve exact identifiers,
defaults, units, permissions, and links. Use placeholders for secrets and
label illustrative output.

Check affected claims against the relevant public interface. Flag conflicts
between documented and observed behavior. Skip setup for wording or link
fixes alone. For setup or usage claims, reuse matching evidence or exercise
the example in a clean project with the documented release. A local build
cannot prove registry availability. Avoid live writes or paid calls solely
for validation. State any unverified claims.

- For reorganizing topics or moving pages, read [structure](references/structure.md).
- For generated docs, disputed version claims, or environment-sensitive
  examples, read [verification](references/verification.md).

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
