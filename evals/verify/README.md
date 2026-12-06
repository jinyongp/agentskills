# verify evaluation

## Appearance preservation

| Scenario | Expected decision |
| --- | --- |
| A rendering migration promises unchanged appearance and an accepted capture differs in one tested state | Keep the baseline fixed, inspect the diff under matched conditions, and report the affected state. |
| The old UI cannot run and no trusted baseline exists | Report that parity cannot be established. Do not promote the changed UI capture into the expected result. |

## Reusable project checks

| Scenario | Expected decision |
| --- | --- |
| Asked to capture the existing export check for future runs | Reuse the supported entry point, check readiness, exercise a representative export, inspect the resulting file, and ensure the evidence survives cleanup. |
| Asked to run verification once | Run the scoped checks without adding a persistent procedure. |
| A maintenance pass sees a stale flag, a blocked journey, and a reproducible product regression | Correct the documented flag if supported, record the blocked journey, and retain the expected behavior while reporting the regression. |

## Independent execution — 2026-10-22

[Completed readiness assessment](../upstream-refresh/behavior-results.md) obtained
actual background results, rejected another target's PASS, distinguished failure
from a blocked check, and recovered existing jobs without duplicate dispatches.
The task passed; production providers and comparative benefit remain untested.

## Upstream reinforcement — 2026-10-22

[Source comparison and decision cases](../upstream-refresh/README.md) cover actual
background-check results, target identity, and failed versus unverified outcomes.
Evidence is parent instruction review; earlier results retain their original scope.

## Current coverage

- **Focus:** Validation scope, scheduling, and reuse of evidence.
- **Evidence:** parent instruction/source review; the detailed earlier checks
  and fixtures are linked in the history.
- **Presentation revision — 2026-10-13:** uncommitted documentation working tree.
- **Change:** The record now separates current coverage, the latest recorded cases, and earlier evidence.
- **Environment:** Linux/WSL, Node.js 26.10.0.
- **Checks:** full `uv run check.py` passed: 58 skill formats, 144 tests
  (one skipped), skills CLI discovery/selective installation, and packed
  project/global lifecycle checks. Internal link/anchor checks passed.

- **Limits:** no independent agent or reader study establishes the benefit of
  this presentation revision. Historical counts and passes retain their stated scope.

## Evidence and scope reinforcement — 2026-10-07

Revision checks: body 3936 characters; 55 skill formats/catalogs validated.
Full repository verification passed 131 existing tests and skills@1.7.0 discovery/
installation fixtures. Final wording was format-validated again. This skill was
installed alone into a temporary project through the bundled CLI for Codex and
Claude; all resources, LICENSE and NOTICE.md matched source bytes, runtime links
resolved, and the Claude connection used the shared skill directory. No runtime
code changed; no independent agent effectiveness evaluation was performed.

Parent instruction review in Codex; exact model version not recorded. These cases
check written decision boundaries, not independent agent execution or measured gains.
Earlier verification records below retain their original scope.

| Input | Expected decision supported by the revised rules |
| --- | --- |
| Build passes but required interactive behavior has not been observed | Report build evidence separately and keep behavior verification incomplete. |
| Model review approves while a required check is blocked | Preserve the missing prerequisite and unverified criterion; review cannot replace it. |
| Matching prior evidence covers an unaffected criterion | Reuse that evidence; require no new model review or redundant check. |

## Earlier records

[Dated reviews, executed fixtures, environments, and verification history](history.md).
