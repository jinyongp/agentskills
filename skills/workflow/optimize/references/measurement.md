# Attribution and matched measurement

- **Profile bias.** Inspect the affected request or interval when totals hide a
  stall. Instrumentation can favor one implementation. Measure uninstrumented
  runs separately, as illustrated by the [profiler overhead guidance](https://docs.python.org/3/library/profile.html).
- **Metric choice.** Higher throughput can hide worse tail latency. Fewer
  allocations may leave peak memory unchanged. Measure the user's actual objective
  and include setup when testing cold starts.
- **Noise.** Match cache state and concurrency, alternate versions where possible,
  and consume results so the work runs. Preserve invalid-run warnings and inspect
  outliers. Judge practical benefit against the agreed target. For a zero baseline,
  give an absolute change.
- **Scope.** Limit conclusions to the measured environment and workload. A local
  fixture alone cannot establish production performance. For large suites,
  identify omitted cases and retain the full results for inspection.
