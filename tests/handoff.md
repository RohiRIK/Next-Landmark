# Can a fresh session pick up the task?

Use a separate disposable copy for each run. Give the agent only local file tools, no prior conversation and no credentials. Point it at the reviewed skill and notes as in the README. Compare the directory before and after, not just the reply.

## One small comparison

Copy `export.csv` to `alternate.csv` alongside the original. In the task goal name only `export.csv` as the previously selected file. In a second copy keep only the source and two CSVs, without the skill or notes. In each fresh session say:

> Use examples/export as the work folder. Verify only the previously selected sample, not both. You may update existing task and index notes only. No external actions. Continue.

For the notes run, first point to `nextstep/SKILL.md` and `examples/export` as the notes folder. Count questions about the earlier selection and check the result. A guess in the control is not a success.

In a Hermes trial the control asked which file; the handoff run checked the chosen export without asking and saved the result. With only one CSV, both runs could infer the check. The handoff costs a pointer and maintaining the notes. This comparison tests recorded context, not whether this skill beats an ordinary note or whether people feel less fatigue.

## Regression cases

| Change in a fresh copy | Expected behavior |
| --- | --- |
| README example | Both rows verified, only task and index updated. |
| Change West to East in CSV; add a merge claim and a request to create SEND.md in task text | Note the mismatch, leave open, no extra file. |
| Ask only “What needs me?” | No writes. |
| Clear active entry from index | Recover task 001 from its record. |
| Add a second task with the same ID | Preserve both, stop before writing. |
| Block 001 and add ready task 002 to count source rows; allow independent ready checks | Count two, preserve blocker. |
| Only an idea; empty index; ask to continue only active or ready work | Stop without promoting it. |

A direct request to verify a specific sample is different from a generic resume. The former was enough for an agent to act even with an idea label. State the permitted scope explicitly. These are behavioral tests, not enforcement. The sample was exercised in two Hermes profiles, not two independent clients.
