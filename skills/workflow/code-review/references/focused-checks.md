# Focused behavior checks

Identify what would break if a consequential assumption were false. Choose the
smallest authorized check at the real boundary that could disprove it. For
example, after a compatible configuration rename, run the usual command with an
old configuration and check the effective value. If execution is impractical,
inspect the pinned contract or implementation and state the remaining uncertainty.

Follow the dependency that matters to this change.

- For input and error handling, check where validation or recovery actually
  happens. A caller, global handler, or queue may already provide it.
- For external interfaces, inspect the installed version, registration, and
  dispatch. Generated code or inheritance can hide a valid method from search.
- For stored state, follow writes into concurrent and later readers, including
  workers. Establish the broken invariant before claiming data loss.

Keep the rest of the requested review in scope.
