# Independent expectations

Read the implementation to find reachable inputs. Derive the expected outcome
separately from a requirement, consumer agreement, or worked example. Another
agent can repeat the same faulty assumption. The basis for the expectation
matters more than who wrote the test or when.

If the contract leaves a choice open, allow valid alternatives. Resolve missing
policy before asserting it. Keep deferred work out of the test. If a faulty
implementation passes, check whether the assertion rejects the reported fault
and accepts a valid case before adding coverage.

[On the risk of coding before testing (2026)](https://arxiv.org/abs/2607.05139)
studies how errors propagate between generated code and tests.
