# Reusable project checks

Use this workflow when asked to capture a verification procedure for reuse or
maintain an existing one. Look for a project-owned test, verification guide, or
local skill. Extend the suitable existing entry point. For a new procedure, use
the project's documentation or skill location and keep the first version small.
An ordinary verification request authorizes running its checks within scope.
Creating or editing persistent procedures requires that work to be in scope.

## Capture a procedure

1. **Choose journeys.** Start with representative user-facing behavior that
   recurs in reviews or is hard to verify. For each journey, name the interface,
   expected behavior, and observable effects that would distinguish success
   from failure. Use existing coverage and tools before adding helpers.
2. **Write runnable steps.** Record prerequisites, isolated fixture or test
   account, exact startup and action commands, and how to detect readiness.
   Confirm readiness at the interface being tested. For each journey, give the
   action, expected output or resulting state, side effects to inspect, and
   evidence to retain. Include troubleshooting for known setup failures.
3. **Pair startup with cleanup.** Name how to stop only the resources started
   for the check and remove its scratch state. Keep evidence outside cleanup
   targets. Live writes need their own authorization.
4. **Exercise the procedure.** Start from the stated preconditions, follow a
   representative journey, collect evidence, and confirm it survives cleanup.
   Record the revision, environment, actual outcome, and which journeys were
   exercised. If setup or cleanup is blocked, record the failing step and the
   checks that remain unverified. Keep manual actions explicit.

## Maintain a procedure

Trace selected entries to the current product contract and exercise the changed
or stale journeys. A full audit exercises every listed journey within scope
and reports any unrun entries. Correct stale commands or observations when
evidence supports the correction. If the behavior violates the contract, report
the regression and keep the expected behavior. If you cannot tell, keep the entry
and record what would resolve it. Product fixes need their own authorization.
Preserve prior validation history and record the revision and environment for
the latest observed behavior.
