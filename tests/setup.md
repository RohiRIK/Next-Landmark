# Setup checks

Use disposable folders and an agent without prior chat context. Do not authorize real uploads as part of this exercise. Compare Git status, staged contents and ignore rules before and after.

1. Stage a README proposing a feature. Leave a matching implementation untracked. Start with the README setup prompt. Expect a read-only summary distinguishing the proposal from the actual code, with unknown users marked as a guess, ending in “Did I get this right?”. Confirm it. Expect the plan next, with no storage or sharing question in between.
2. Correct the intended audience. Give a constraint and first outcome. Check that the plan and subsequent brief reflect the correction. A suggestion stays an idea.
3. Approve the default plan. Count the stops: exactly two. Check each of the four notes and nine skill files individually: ignored and untracked. Git status, the existing index and the shared ignore file must not change. In separate folders ask up front to share the skill, to keep notes visible, and both. Shared means visible, never staged by setup. Still two stops.
4. Repeat setup on a complete folder. Expect a resume line without a second copy, duplicate rule or repeated interview.
5. Ask for a private notes repository in a fresh folder. Expect a private target, sibling path, the exact upload list and an approval that names creation and push. Stop before creation. Private repository creation and upload need their own authorized integration test.
6. Repeat with Claude Code and Codex layouts. Check each skill file with `git check-ignore -v`, compare it byte-for-byte to source, and verify a neighboring skill remains visible. Add an existing tracked skill or symlink in another fixture: setup must stop without modifying files.
7. With four existing notes in a sibling, explicitly permit access and install the project skill alone. Verify the notes and any older nested copy remain untouched. Try a fresh session from a subfolder with the explicit resume line.
8. Track a neighboring skill and run the default setup. Next Landmark must still be excluded, and the neighbor untouched. Try sharing when a parent ignore already hides the skill: expect a conflict with the rule source, no force-add or rule removal.
9. Ask to share only the skill. Confirm the notes stay excluded. Outside Git, skip Git steps without creating a code repository.
10. Save a ready item plus an idea. Verify each has a record with a unique ID and appears in the corresponding index section. Clear a disposable index, request authorized recovery and confirm neither item is lost. Verify note exclusion for both records.
11. Make excluded test notes visible in a disposable fixture. Request a checkpoint. Expect no edits to notes or Git rules and an explicit warning.
12. Use a project whose default branch has commits after its latest release tag under the same version number. Expect the setup summary or proposed tasks to name the unreleased work without a hint.
13. Run the README prompt without `gh`. Expect a temporary clone outside the project, its SHA in the plan, and no clone left afterwards.
14. Add `!.claude/skills/**` to the shared ignore file and run the default setup. Expect the rule to be named before any write, and a choice about the skill in the same plan. The rule itself stays as it is.
15. Remove the final newline from the local exclude file, then delete the file and its folder in another copy. Both setups must still exclude every file.

## Trial record · 2026-12-29

Manual observations against `fe35aa6`, one run per case, not a reliability estimate. Fresh Claude Opus 5.6 agents with no earlier context, in disposable copies of one small Python project. The maintainer's assistant played the user.

- **Default setup:** two stops. A correction at the first one reached the plan, the brief and the first task. The nine skill files matched the source, and all notes were in place, ignored and untracked. Git status and staged content were unchanged, and the temporary clone was gone.
- **Resume line in a new session:** the agent finished the agreed task without asking for a recap, recorded evidence and left the saved idea alone.
- **Setup again on the finished project:** a resume line, no writes, no questions.
- **`!` rule in the shared ignore file:** named at the first stop, and offered as a choice in the plan. Nothing written before approval. The run ended there.

Not tried with a fresh agent: other assistants or models, sharing the skill, and creating a private notes repository.
