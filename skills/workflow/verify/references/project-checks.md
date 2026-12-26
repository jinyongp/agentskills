# Reusable project checks

When asked to write or maintain a procedure, extend the project's existing
test or guide where possible. Give a reproducible starting state, setup,
readiness signal, action and expected observable result. Cover known setup
failures and how to clean up only the resources created by this check.
Use isolated data unless live effects are authorized.

When execution is in scope, exercise changed journeys from setup through cleanup.
Record the tested revision, environment, actual results and any unrun steps.
A full audit covers every requested journey. Correct stale instructions,
but report product regressions without weakening the expected behavior.
