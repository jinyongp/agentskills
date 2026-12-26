# Suggest useful cases

Look for a change in behavior that existing checks could miss. Examples include
an expired permission during a retry, reordered messages, or a value exactly at
a documented limit. An internal column size or timeout alone cannot establish a
product rule.

For each useful idea, give the trigger, expected observation, and where a check
could catch the fault. Prioritize distinct failures by impact and likelihood.
Separate uninspected coverage from confirmed gaps. If current checks already
cover the risks, say so and stop.
