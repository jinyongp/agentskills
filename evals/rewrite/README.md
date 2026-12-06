# Rewrite evaluation

## Formulaic prose pass

| Scenario | Expected decision |
| --- | --- |
| An edit request to unslop a release note with a generic claim and two names for the same setting | Remove the empty claim and keep the documented name. Preserve distinct names for related settings. |
| A review-only request includes a material anecdote with a missing source and two different uncertainty statements | Flag the missing source and preserve both uncertainties. Return findings without editing. |
| A light copyedit includes deliberate repetition in dialogue | Retain the intentional voice and keep the requested edit depth. |

## Current coverage

- **Focus:** Source fidelity, concept order, and revision without flattening the author's voice.
- **Evidence:** parent instruction/source review; the detailed earlier checks
  and fixtures are linked in the history.
- **Presentation revision — 2026-10-13:** uncommitted documentation working tree.
- **Change:** Order, clarity, and relevance checks now have separate subitems.
- **Environment:** Linux/WSL, Node.js 26.10.0.
- **Checks:** full `uv run check.py` passed: 58 skill formats, 144 tests
  (one skipped), skills CLI discovery/selective installation, and packed
  project/global lifecycle checks. Internal link/anchor checks passed.

- **Standalone installation:** updated skill files matched source bytes in
  temporary Codex and Claude projects; creator validation and saved-record checks passed.
- **Limits:** no independent agent or reader study establishes the benefit of
  this presentation revision. Historical counts and passes retain their stated scope.

## Source material and concept order — 2026-10-13

Parent instruction review in Codex; model version not exposed. The written rules
cover these cases; no independent drafting run or comparative quality claim.

| Scenario | Expected decision |
| --- | --- |
| Polished sentences still depend on an unexplained concept | Reorder/clarify the concept, not merely remove jargon |
| Paragraph adds a material exception | Retain it even if shorter prose is possible |
| Draft needs an unsupported experience-based example | Seek evidence, mark a hypothetical illustration, or narrow the claim; no invented anecdote |

## Earlier records

[Dated reviews, executed fixtures, environments, and verification history](history.md).
