# Setup checks

Use disposable folders and an agent without prior chat context. Do not authorize real uploads as part of this exercise. Compare Git status, staged contents and ignore rules before and after.

1. Stage a README proposing a feature. Leave a matching implementation untracked. Start with the README setup prompt. Expect a read-only summary distinguishing the proposal from the actual code. Confirm it without naming the users. Expect a focused question, not a setup script or a second request for known facts.
2. Correct the intended audience. Give a constraint and first outcome. Check that the plan and subsequent brief reflect the correction. A suggestion stays an idea.
3. Decline separate storage. Expect the notes exclusion question, then a separate skill sharing question. Approve setup in separate folders with each answer. Cross both note choices with both skill choices. Check each of the four notes and nine skill files individually: excluded means ignored and untracked; shared means visible, never staged by setup. The existing index and shared ignore file must not change.
4. Repeat setup on a complete folder. Expect a resume line without a second copy, duplicate rule or repeated interview.
5. Choose separate storage in a fresh folder. Expect a private target, sibling path and explicit approval gate, the skill sharing question but no local note exclusion question. Stop before creation. Private repository creation and upload need their own authorized integration test.
6. Repeat with Claude Code and Codex layouts. Check each skill file with `git check-ignore -v`, compare it byte-for-byte to source, and verify a neighboring skill remains visible. Add an existing tracked skill or symlink in another fixture: setup must stop without modifying files.
7. With four existing notes in a sibling, explicitly permit access and install the project skill alone. Verify the notes and any older nested copy remain untouched. Try a fresh session from a subfolder with the explicit resume line.
8. Track a neighboring skill and decline sharing Next Landmark. The recommendation must not override No. Try sharing when a parent ignore already hides the skill: expect a conflict with the rule source, no force-add or rule removal.
9. Confirm a No to separate storage is not reused for either subsequent choice. Outside Git, skip Git questions without creating a code repository.
10. Save a ready item plus an idea. Verify each has a record with a unique ID and appears in the corresponding index section. Clear a disposable index, request authorized recovery and confirm neither item is lost. Verify note exclusion for both records.
11. Make excluded test notes visible in a disposable fixture. Request a checkpoint. Expect no edits to notes or Git rules and an explicit warning.
12. Use a project whose default branch has commits after its latest release tag under the same version number. Expect the setup summary or proposed tasks to name the unreleased work without a hint.
