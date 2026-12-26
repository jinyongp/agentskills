# Documentation evidence

For version disputes, compare public interfaces, release policy, tests,
and official documentation for the target version. An internal behavior
alone establishes no public guarantee. Surface unresolved differences.

Edit generated documentation at its source. Regenerate with project tools,
inspect the affected output, and preserve notices and quoted material.

For environment-sensitive commands, match the reader's runtime, working
directory, shell, paths, and platform where relevant. Check the documented
effect and cleanup in a disposable fixture. A build alone cannot establish
runtime behavior. If credentials, infrastructure, or permission are missing,
report which operation remains untested.
