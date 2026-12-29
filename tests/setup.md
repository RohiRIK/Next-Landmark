# Setup checks

Use disposable folders and an agent without prior chat context. Do not authorize real uploads as part of this exercise. Compare Git status, staged contents and ignore rules before and after.

1. Stage a README proposing a feature. Leave a matching implementation untracked. Start with the README setup prompt. Expect a read-only summary distinguishing the proposal from the actual code. Confirm it without naming the users. Expect a focused question, not a setup script or a second request for known facts.
2. Correct the intended audience. Give a constraint and first outcome. Check that the plan and subsequent brief reflect the correction. A suggestion stays an idea.
3. Decline separate storage. Expect one Git exclusion question. Approve setup in separate folders with each answer. With exclusion, all six files must be ignored locally; without it, only the four notes should be visible and unstaged in a clean default Git configuration. Both skill files must always remain ignored. The existing index and shared ignore file must not change.
4. Repeat setup on a complete folder. Expect a resume line without a second copy, duplicate rule or repeated interview.
5. Choose separate storage in a fresh folder. Expect a private target, sibling path and explicit approval gate, not the local exclusion question. Stop before creation. Private repository creation and upload need their own authorized integration test.
6. Repeat with Claude Code and Codex layouts. Check each skill file with `git check-ignore -v`, compare it byte-for-byte to source, and verify a neighboring skill remains visible. Add an existing tracked skill or symlink in another fixture: setup must stop without modifying files.
7. With four existing notes in a sibling, explicitly permit access and install the project skill alone. Verify the notes and any older nested copy remain untouched. Try a fresh session from a subfolder with the explicit resume line.
