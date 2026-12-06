# Repository instructions

This repository distributes standalone Agent Skills through its bundled CLI and the skills CLI.

- Before a new substantive task, read `skills/tooling/index/SKILL.md`, follow the matching task decision route or catalog fallback, and read the applicable skills before starting work. Reuse loaded instructions during the same task; reconsider selection when scope changes.
- Write all documentation, skill instructions, references, catalogs, and evaluation notes in English.
- Keep installable skills at `skills/<category>/<skill-name>/SKILL.md`.
- Keep skill names unique across the repository and equal to their directory names.
- Use lowercase ASCII letters, digits, and single hyphens for skill and category names.
- Keep each skill self-contained. Bundle runtime references, scripts, and assets inside its directory.
- Use skill-root-relative paths for bundled files. Repository instructions are for maintainers, not installed skill dependencies.
- Keep templates under `templates/` with a `.tmpl` extension.
- Prepare new skills with `uv run new_skill.py <category> <name>`, then write the generated instructions and evaluation cases.
- Keep root/category catalogs and authored task decision routes current when adding, moving, or removing a skill.
- Follow `CONTRIBUTING.md` for authoring and verification.
- Task skills follow current user instructions and repository tool requirements; tool-specific skills declare their scope and prerequisites.
- Saved task records follow user/project paths; otherwise use .agents/artifacts/<run-id>/<skill-name>/ at the target project root. Include the self-contained convention from templates/saved-records.md.tmpl in every skill.
- Keep descriptions within 300 characters and SKILL.md bodies within 4,000 characters. Include only task-changing guidance; preserve essential context and boundaries.
- Use synthetic, independent examples in all skills and supporting guidance. Describe the relevant traits directly without using real brands, products, or the maintainer's repositories or code as teaching examples, even with names changed. Preserve actual tool usage, attribution, and exact inputs for reproductions and source-bound deliverables.
- Load references only for a stated condition. Execute bundled helpers without reading their source by default.
- Use scripts for repeated mechanical inspection or large-output reduction. Start with bounded summaries; request only relevant detail, with explicit omission counts and pagination.
- Define and test inspection output limits, including large inputs and failures. Never treat truncated information as complete or shorten exact paths silently.
- Add tests for meaningful uncovered behavior, reuse existing checks, and keep maintenance cost proportional. Follow the testing principles in CONTRIBUTING.md.
- Run `uv run check.py` for full verification, or `uv run check.py validate` for skill format and catalog checks; both refresh the index first. CI adds `--locked` and `--check-index` to enforce the dependency lockfile and reject stale generated files without rewriting them.
- Preserve third-party licenses and attribution. Original repository content uses MIT.
- Keep attribution and source-license notices in each skill's LICENSE and NOTICE.md, outside runtime instructions and references. Retain task-relevant technical source links.
- Use `rg` for searches and preserve unrelated changes.
- Validate each meaningful work unit before committing it. Keep independent changes in separate Conventional Commits.
- For workspaces under `/home/`, run environment-sensitive tooling in interactive Linux bash using Linux paths.
