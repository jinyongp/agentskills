---
name: optimize
description: Benchmark latency, throughput or resource use. Improve measured bottlenecks when optimization is requested.
license: MIT
metadata:
  author: jinyongp
  category: workflow
---

# Optimize

Use the requested or existing harness on a representative workload. Set a run
limit. Benchmarking alone permits no product changes. Production load, paid
calls, deployment and host tuning need their own authorization.

**Measure.** Check equivalent results before comparing performance. Repeat
under matched inputs, build, environment, concurrency, cache and startup
conditions. Keep profiling separate from timing. For unclear metrics or noisy
comparisons, see [measurement](references/measurement.md).

**Optimize only when asked.** If the target is already met, stop. Use a
profile or focused experiment to locate the bottleneck. Prefer the smallest
change that preserves outputs, errors, isolation and resource lifetimes.
Changes to freshness or fidelity need agreement.
For caching, batching, concurrency, algorithm or I/O changes, check the
relevant [tradeoffs](references/tradeoffs.md). Remove temporary instrumentation,
verify correctness and repeat the same benchmark.

Report the workload, revisions, command, sample count, values, units and spread.
Keep raw samples and warnings. Disclose failed runs and exclude them from
estimates. A single run or a difference within noise cannot establish a gain.
Use only agreed thresholds.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
