---
name: api-design
description: Design or review consumer-facing HTTP, RPC, SDK and message contracts, including compatibility and failure semantics.
license: MIT
metadata:
  author: jinyongp
  category: workflow
---

# API Design

Start from the consumer's task, current callers and supported versions. Reuse the
protocol and conventions that fit. Propose only missing behavior. Review returns
findings, and design alone authorizes no implementation or publication.

Specify the values, defaults, effects and failures callers need to handle. Define
who may act on which resources and fields. Validate before side effects. Make
distinctions such as omitted versus null explicit where they affect behavior.

- For HTTP methods, routes, responses or caching, use the relevant sections of
  [references/http.md](references/http.md). Prefer resource-oriented routes
  for new HTTP contracts.
- For serialization or changes to supported contracts, check
  [references/compatibility.md](references/compatibility.md). Even an added
  field can break a strict decoder.
- For permissions, error handling, retries, concurrency, traversal or asynchronous
  work, consult [references/operations.md](references/operations.md) as needed.

Use examples or existing consumer checks to show what the contract promises
and where it can break. Identify actual provider behavior separately from
proposed or schema-only behavior. Flag unverified consumers.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
