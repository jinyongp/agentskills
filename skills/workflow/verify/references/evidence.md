# Pending checks and reuse

For a background or delegated check, obtain the actual result for the job,
command and target. A launch receipt, worker exit or missing result leaves
the behavior unverified. Continue independent work without duplicating the job.

Reuse a pass only if the relevant code, configuration, runtime, fixtures and
execution conditions still match. A commit ID can miss local edits. A caller
can change behavior when its dependencies change, even if its own file did not.

After a fix, identify affected checks and failed required integration checks.
Rerun them when execution is in scope. Otherwise report the gap. Keep the
earlier result tied to the state it tested.
