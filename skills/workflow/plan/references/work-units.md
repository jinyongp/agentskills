# Splitting a plan

Group changes that must work together, even across layers. Split where a result
can be checked independently or another step consumes it. Shared files alone
do not impose an order. For each part, identify the affected code, observable
result and useful check. Preserve agreed priorities, acceptance criteria,
source links and required integration checks. Keep open decisions separate
from executable work.

For a migration with live consumers, plan how old and new versions coexist,
how to verify and recover moved data, and when the old path can be retired.
Skip transition stages that the actual deployment does not need.

If a decision changes, identify the affected work and any stale plans or
handoffs. Update only authorized records. For work that will resume elsewhere,
link decisions, constraints and evidence that cannot be recovered from the code.
Keep unresolved questions with the work they block.
