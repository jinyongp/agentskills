# Choose a testing skill

| Goal | Skill |
| --- | --- |
| Assess coverage, suggest cases or add tests | [test](../skills/workflow/test/SKILL.md) |
| Fix flaky tests or cut suite costs while preserving failure detection | [test-maintenance](../skills/workflow/test-maintenance/SKILL.md) |
| Run existing checks, prepare manual QA or assess completion | [verify](../skills/workflow/verify/SKILL.md) |

You can ask `test` for a specific technique or describe the risk. For example,
a calculation may need a unit test, a database write an integration test,
and a file download an end-to-end test. Contract tests check compatibility
between a provider and its consumers. Property-based tests explore a rule
across generated inputs. If existing checks already catch the failure, reuse them.

Ask for execution as well if you want the proposed checks to run.

[Back to the collection](../README.md#testing-workflows)
