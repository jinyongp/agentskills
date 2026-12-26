# Review completeness and design cost

For a shortcut, trace the user or caller path that loses required behavior,
access, compatibility, or recovery. Respect the limits of an agreed prototype
or supported subset.

Check for reachable harm such as unintended data loss or cross-account
access even in a limited implementation. If a missing requirement changes
whether a fix is appropriate, clarify it while reviewing unaffected areas.

For extra structure, identify the work it creates or removes for callers,
such as coordinating state, configuration, cleanup, or error handling. Compare
a simpler alternative under the same constraints. A wrapper can own cleanup
with one caller. A package may cover a real platform gap. Recommend a change
only for a demonstrated cost or failure.

Before recommending fewer tests, check that each distinct behavior remains
observable through the replacement. Passing an outer test does not establish
that it exercised a lower-level failure.
