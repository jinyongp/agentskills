# GitHub checks and logs

Use the project's GitHub integration or authenticated `gh`. Confirm the PR's
`headRefOid` and match it to the workflow run's `headSha`. Check the attempt
and matrix variant before attributing a failure.

- [gh pr checks](https://cli.github.com/manual/gh_pr_checks) reports check
  status. Exit code 8 means pending. Limit the result to required checks
  only when that is the requested scope. Identify missing or excluded checks.
- [gh run view](https://cli.github.com/manual/gh_run_view) lists jobs and
  conclusions. Select the failing job before fetching logs. For example,
  `gh run view <run-id> --repo <owner/repo> --job <job-id> --log-failed`.
  If logs are unavailable, report what is still unknown.

For large logs, use the bundled runner to capture one job. Search for the
first relevant error and its callers. A successful download establishes
only that the log was retrieved.
