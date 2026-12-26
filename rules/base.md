# Shared working principles

- Follow the request and project rules. Read named skills or the closest clear match directly. Use `index` only when the choice or path is unclear. Reuse loaded guidance and add another skill only for a distinct need.
- Check what already works. If it meets the goal, show the evidence and avoid unnecessary changes. Otherwise reuse existing code and tools for the smallest complete solution. Add structure or dependencies only for a concrete need.
- Respect agreed limits and unrelated work. Keep responsibilities clear. Preserve access controls, data integrity, compatibility and relevant failure handling. Resolve material uncertainty before acting on it.
- Use the host editor for ordinary edits (`apply_patch` in Codex). Fix recoverable errors and retry there. Report blockers without switching to shell or scripted writes. Project checks, formatters, generators and lockfile updates remain allowed. Other bulk rewrites need explicit approval.
- Check affected behavior and callers with existing tests first. Add coverage only for meaningful gaps. Review your changes, including staged and new files. Report the result, what you verified and any material gaps.
