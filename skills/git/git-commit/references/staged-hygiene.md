# Staged hygiene

Inspect the requested index snapshot, including new, renamed and binary files.
Use `git diff --cached` and staged blobs such as `git cat-file -s :<path>` for
size. Working copies can differ. For large inputs see `references/inspection.md`.

Check suspected credentials, local data, debugging changes, generated files and
large assets against their purpose and project rules. Legitimate fixtures,
logging and configuration references can be intentional. Cite paths and lines
with redacted evidence. Never print a full secret.

When asked for a gate, pass only complete inspection with no blocking concerns.
Block on supported issues or missing required evidence. Refresh after index
changes. Inspection alone authorizes no cleanup or Git mutation.
