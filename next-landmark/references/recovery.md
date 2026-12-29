# Recovery · reconcile without guessing

Keep the calling mode and permissions. A status request is read-only; a pause permits only a checkpoint. Compare the index with task IDs, decisions, actual artifacts, pending changes and available verification evidence. Never discard edits, change branches, revert, re-run failed actions or infer deployment from a merge.

- Empty or stale index: inspect task records, including blocked and deferred ones. Preserve legacy index-only ideas; flag missing records and ask before converting them. Rebuild only during an authorized write, after task records are consistent.
- Interrupted change: identify what landed and what did not. Preserve uncommitted work. Continue only at a proven gap within the live request.
- Done without evidence or newly contradicted: report unverified. On authorized repair reopen only affected criteria and preserve prior evidence and reason.
- A changed decision: identify dependent tasks and checks; unaffected work stands.
- Conflicting writers, missing task records, ambiguous source of truth or duplicate IDs: preserve both sides and ask one precise question before writing.

For an authorized repair, save the reconciled checkpoint via [handoff](handoff.md). Return to the caller without widening scope. A recovery request alone ends here.
