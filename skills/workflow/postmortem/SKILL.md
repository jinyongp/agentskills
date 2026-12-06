---
name: postmortem
description: "Create, review, or update incident postmortems from evidence: impact, timeline, contributing factors, response, and follow-up proposals. Use for durable incident records; live response, bug fixing, and work-session retrospectives are separate."
license: MIT
metadata:
  author: jinyongp
  category: workflow
---

# Postmortem

Create, review, or update a durable incident record. Preserve requested mode,
audience, format, and destination. Review returns findings; document work grants
no other authority.

## Core rules

- **Evidence over certainty.** Link material claims to logs, metrics, alerts,
  deploy records, or attributed recollections. Separate facts, estimates,
  hypotheses, and unknowns. Retain unresolved conflicts; absent evidence proves
  neither no impact nor a missing control.
- **Learning without blame.** Describe actions and the information available at
  the time, then supported mechanisms and conditions. Preserve accountability
  without inventing motives or process failures, forcing one root cause, or
  requiring a fixed analysis method.
- **Document authority.** This is not live incident response or bug fixing.
  Recording follow-ups does not authorize runtime changes, issue creation,
  messages, or publication; follow current authorization for those actions.

## Reconstruct and assess

1. **Frame.** Identify the incident, service/environment, known status,
   evidence window, and existing record. Use supplied severity and assignments;
   leave unknowns open. Ask only for facts that block the requested result;
   incomplete evidence can support a provisional draft with explicit gaps.
2. **Inspect selectively.** Start with a source inventory and available summaries.
   Limit each inspection response to 6,000 characters; filter by relevant windows
   and events. Report totals, omissions, and next cursor/range; label unknown
   counts. Recover needed pages or record the gap; truncated logs
   are incomplete. Keep exact references; redact credentials and needless personal data.
3. **Timeline and impact.** Distinguish impact start, detection, mitigation, and
   confirmed recovery. Preserve timestamp precision, timezone, and clock uncertainty;
   normalize only with a known offset. Label duration endpoints and estimates.
   Quantify affected users/requests with denominator and window when known.
   Do not infer no data loss,
   contractual breach, or recovery from silence or a successful mitigation command.
4. **Explain.** Connect supported triggers and mechanisms to impact; distinguish
   conditions from hypotheses. Assess detection and response. For uncertain causes,
   retain alternatives and evidence needed to decide.
5. **Follow-ups.** Propose proportionate actions tied to observed failures or gaps,
   with an outcome and verification. Separate proposals from agreed/completed work.
   Record owners, dates, priorities, and tracker links only when supported;
   mark unresolved assignments rather than inventing commitments.
6. **Check.** Trace material claims, chronology, arithmetic, links, and completion
   claims to evidence. When updating, correct dependent impact, durations, analysis,
   and actions; identify material corrections and their source. Preserve unrelated
   content. Report unresolved contradictions and review limits.

## Deliver

Return inline by default. For a new record without a project format,
read and adapt [templates/postmortem.md.tmpl](templates/postmortem.md.tmpl).
Save incident files only when requested; use the project destination
or `docs/postmortems/YYYY-MM-DD-<slug>.md`. Do not overwrite an existing record
unless updating it was requested. Distinguish incident status from document status;
state gaps and next steps without claiming review or execution.

## Saved records

Save only when requested or needed by this workflow. User/project paths take
precedence; default: `<project-root>/.agents/artifacts/<run-id>/<skill-name>/`.
Use a UTC timestamp plus unique suffix for a new run; reuse an explicitly shared ID.
Add a short `summary.md` linking raw evidence when useful. Preserve existing files
unless updating them was requested. Return exact paths; commit or publish records
only when requested. Disposable command files use OS temp.
