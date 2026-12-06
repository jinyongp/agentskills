# Incident: Reservation timeouts on 2026-10-30

- Affected service: reservation requests; environment and incident ID not supplied.
- Incident status: resolved; cause investigation remains open.
- Document status: provisional draft, not recorded as reviewed.
- Evidence window: supplied events from 2026-10-30 00:01:00 to 00:16:00 UTC, plus undated investigator notes. Later operational evidence is unavailable.
- Severity and participant assignments: not supplied.

## Summary

Reservation timeouts were first observed at 00:02:00 UTC (09:02:00 UTC+09:00). A customer report followed at 00:04:00 UTC, and the timeout alert fired at 00:07:30 UTC. A metrics sample at that timestamp showed a 22% request timeout rate. A rolling worker restart began at 00:14:00 UTC; request metrics returned to baseline at 00:16:00 UTC. These events establish a 14-minute observed timeout window. The actual onset may have been earlier. The incident is resolved according to the investigator notes, but the cause remains unconfirmed. ([Events](../../events.csv); [investigator notes](../../investigator-notes.md))

Release 17 preceded the first observed timeout by one minute. Connection-pool exhaustion is a hypothesis, with no supplied experiment or log establishing that the release caused the failures. Recovery followed the restart, but its causal mechanism is also unconfirmed. No rollback was performed. ([Events](../../events.csv); [investigator notes](../../investigator-notes.md))

## Impact and timing

The affected capability was reservation requests. One customer report is recorded; the unique affected-user count is unknown. The 22% timeout rate belongs to the sample recorded at 00:07:30 UTC. Its request-count denominator, sampling window, and population scope are not supplied. It is neither an established incident-wide rate nor a measured peak. Failed-request totals, business losses, severity, and any SLA breach are unknown. Data loss and data-integrity effects are not established by the supplied evidence. ([Events](../../events.csv), support-ticket and metrics-snapshot entries; [investigator notes](../../investigator-notes.md))

| Boundary | Recorded time on 2026-10-30 | Evidence and limits |
| --- | --- | --- |
| Actual impact began | Unknown | Available traces cannot establish an earlier actual onset. |
| First observed impact | 00:02:00 UTC / 09:02:00 UTC+09:00 | Request-trace event in [events.csv](../../events.csv), line 3. |
| Customer report | 00:04:00 UTC / 09:04:00 UTC+09:00 | Support-ticket event, line 4; when an operator first became aware is unknown. |
| Automated detection | 00:07:30 UTC / 09:07:30 UTC+09:00 | Timeout-alert event, line 5. |
| Mitigation action began | 00:14:00 UTC / 09:14:00 UTC+09:00 | Rolling worker restart, line 7. Restart completion and the time its effect began are unknown. |
| Recovery confirmed | 00:16:00 UTC / 09:16:00 UTC+09:00 | Metrics returned to baseline, line 8; the notes identify this as confirmed recovery. |

Durations calculated from the recorded timestamps:

- First observed timeout to confirmed recovery: **14 minutes**. This is the observed window, not a proven total duration from actual onset.
- First observed timeout to alert: **5 minutes 30 seconds**.
- Customer report to alert: **3 minutes 30 seconds**.
- Alert to restart start: **6 minutes 30 seconds**.
- Restart start to confirmed recovery: **2 minutes**; this is elapsed time, not proof of restart causality or completion.

## Timeline

All entries occurred on 2026-10-30. UTC+09:00 timestamps have been normalized using their explicit offset. Timestamp strings specify seconds; clock synchronization and measurement accuracy are not documented. Line numbers refer to [events.csv](../../events.csv), including its header.

| UTC | UTC+09:00 | Recorded event | Supplied evidence reference |
| --- | --- | --- | --- |
| 00:01:00 | 09:01:00 | Release 17 deployed. | Line 2, release audit. |
| 00:02:00 | 09:02:00 | First observed reservation timeouts. | Line 3, request trace; original timestamp uses UTC+09:00. |
| 00:04:00 | 09:04:00 | One customer reports timeouts. | Line 4, support ticket. |
| 00:07:30 | 09:07:30 | Timeout alert fired. | Line 5, alert history; original timestamp uses UTC+09:00. |
| 00:07:30 | 09:07:30 | Sample reports a 22% request timeout rate. | Line 6, metrics snapshot; sample denominator and window unknown. |
| 00:14:00 | 09:14:00 | Rolling worker restart started. | Line 7, operator transcript; completion not recorded. |
| 00:16:00 | 09:16:00 | Request metrics returned to baseline. | Line 8, recovery check. |

## Mechanisms and contributing factors

The supplied records establish ordering, but do not establish a final cause or confirmed contributing mechanism. Connection-pool exhaustion remains a hypothesis. Pool telemetry correlated with timeout traces would help determine whether exhaustion occurred and how it related to request failures. Retry behavior is another proposed investigation; the records do not establish that retries amplified the incident. ([Investigator notes](../../investigator-notes.md))

Release 17's proximity to the observed onset warrants investigation, but is insufficient to attribute the failures to the release. Likewise, the recovery after restart does not establish what the restart changed or exclude another explanation. Logs, configuration/deploy differences, or a controlled reproduction would be needed to distinguish these possibilities. Those records are not supplied.

## Response assessment

The trace, customer report, alert, metrics snapshot, and recovery check provide distinct evidence of impact, detection, and recovery. The recorded customer report preceded the alert by 3 minutes 30 seconds. The evidence does not establish alert thresholds, operator acknowledgment, decision timing, or whether that interval was expected. No conclusion about a missing control or responder delay can be drawn. ([Events](../../events.csv))

Operators started a rolling worker restart and subsequently observed baseline request metrics. The recovery check supports recovery separately from the restart command. The notes explicitly record that no rollback occurred. The rationale for the response choice and the information available to operators at the time are not supplied. ([Events](../../events.csv); [investigator notes](../../investigator-notes.md))

## Follow-up proposals and recorded commitments

All actions below are proposals. No action owner, deadline, priority, or tracker link is assigned in the supplied evidence, and no action is recorded as agreed or completed. No operational work or ticket creation is authorized by this report.

| Gap | Proposed action and intended outcome | Verification | Assignment and target |
| --- | --- | --- | --- |
| Pool-exhaustion hypothesis remains unconfirmed. | Review available pool occupancy, wait-time, and timeout evidence around the incident; if evidence is unavailable, document what telemetry would be needed. | A cited assessment confirms, rejects, or explicitly leaves the hypothesis unresolved. | Owner, deadline, priority, and tracker unresolved. |
| Retry behavior is unknown. | Inspect retry policy and available request traces for retry patterns during the observed window. | A documented finding identifies retry behavior and its supported relationship to load or timeouts, or records the evidence gap. | Owner, deadline, priority, and tracker unresolved. |
| Deployment and restart mechanisms are unconfirmed. | Compare release changes and available worker/dependency evidence with the timeline; identify a reproduction or other evidence that could distinguish explanations. | A causal assessment separates supported mechanisms from remaining correlations and alternatives. | Owner, deadline, priority, and tracker unresolved. |
| Impact scope and alert timing cannot be fully assessed. | If further evidence becomes available, recover the metrics denominator/window, request totals, actual-onset evidence, and alert criteria. | Update impact and detection conclusions with cited values, or retain each unknown explicitly. | Owner, deadline, priority, and tracker unresolved. |

## Open questions and evidence limits

- Did impact begin before the first traced timeout? The notes state that available traces cannot establish an earlier onset.
- How many requests and users were affected, and what was the sample window and denominator for the 22% rate?
- Did pool exhaustion occur, did retry behavior contribute, and did Release 17 cause or merely precede the failures?
- What changed during the restart, when did it complete, and what establishes its relationship to recovery?
- What were the environment, severity, business and data-integrity effects, SLA implications, and responder decision context?
- Was baseline behavior sustained after the last supplied event? No later observation window is supplied.

The complete supplied evidence consists of seven event rows in [events.csv](../../events.csv) and [investigator-notes.md](../../investigator-notes.md). The underlying release audit, trace, ticket, alert history, metrics snapshot, operator transcript, and recovery check are named by the CSV but are not supplied as separate records. This draft relies on those summaries and the attributed investigator notes; it does not claim direct inspection of the underlying sources. No conflicting timestamps appear after offset normalization, but clock synchronization remains unverified. No further incident facts are available for this draft.
