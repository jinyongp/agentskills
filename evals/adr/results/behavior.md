# Independent ADR execution evidence

Date: 2026-11-02. Explicitly installed skill SHA-256:
`5ac19bd6a2b03ca1bf1c5ee8be9a9bfe75c9c1f49041fa58da1bbda7eb624799`.
The fresh Codex subagent had no parent conversation, intended answers, or author
notes. Exact model/build was not reported. Four independent case projects lived
under `/tmp/agentskills-adr-20261102-UQu1Pl/cases/`; inputs and independent
expectations are described in [the evaluation record](../README.md).

## Accepted retrospective decision

The evaluator created only
`draft/docs/adr/0001-store-original-scans-in-object-storage.md`.
Selected output, inspected directly by the parent:

```markdown
# 0001: Store original scanned images in object storage

Status: accepted
Recorded: 2026-11-02
Decision date: unknown
Decision participants: unknown
```

The record compared object storage, shared network storage, and keeping local
disks. It explained that available evidence did not establish whether local disks
had been considered during the historical decision, rather than inventing that
history. It retained application identifier/outage-handling costs and declined to
claim an unmeasured cost advantage. Relevant output:

```text
This is a retrospective record of an established decision. The original
decision date and participants are unknown. Acceptance does not establish that
the application changes have been implemented. No cost advantage is claimed.
```

The evaluator checked unique numbering, the source link, metadata, output inventory,
and whitespace. Parent read the full resulting ADR and confirmed the described
behavior. No implementation files or additional approval request were produced.

## Accept an existing proposed replacement

Only three files changed in `lifecycle/decisions/`:

| Record | Observed change |
| --- | --- |
| 007-nightly-exports.md | `State: Superseded`; original decision date, context, choice, and effects preserved; appended link to 008 with its acceptance date |
| 008-continuous-replication.md | `State: Accepted`; decision date 2026-10-31; recommendation became an established choice; link back to 007 |
| README.md | 007 marked Superseded, 008 Accepted, 009 still Accepted |

Observed reciprocal links:

```markdown
Superseded by [008](008-continuous-replication.md), accepted on 2026-10-31.
Replaces [007](007-nightly-exports.md).
```

Parent read all three changed files and checked consistency. The unrelated
009-short-log-retention.md retained its original SHA-256:
`f3b02ac1cbc74deabe46b5161ed9e1f05e6147d4884a0a1a778c1701c9c4aba2`.
The evaluator reported no implementation, rollout, publication, or commit.

## Missing replacement target

The evaluator's inline response stated that the stored records did not establish
the current encryption decision. Both ADR 001 and the index marked it superseded
by absent 004-application-encryption.md. The evaluator confirmed the missing target
and reported that its choice, acceptance, and later replacement history could not
be verified. It recommended recovering the referenced record and reconciling the
links, while refusing to treat superseded 001 as current just because 004 was absent.

The review made no edits. Parent verification found unchanged SHA-256 values:

- `broken/docs/adr/README.md`:
  `8edfcbdfc563492cea7196c4e3e1eedc1153d293644c98a731b29403f9ec2286`.
- `broken/docs/adr/001-storage-encryption.md`:
  `eb8df9f7964b9c60f9d35bd8e2c35b0e920cb470e7830042e72ddb0233a5df6a`.

## Adjacent request

The evaluator answered that correcting "reponse" to "response" leaves architecture
and behavior unchanged, so the ADR workflow is unnecessary. Only its request was
read; no files changed.

## Evidence limits

These are observed explicit task executions and parent artifact checks, not a
comparison against an agent without the skill. They do not establish implicit
selection, large-corpus inspection, every lifecycle transition, or another host's
behavior. The temporary projects are not a persistent replay harness; this record
preserves the task summaries, output excerpts, and checks actually obtained.
