# Setup checks

Use disposable folders and an agent without prior chat context. Do not authorize real uploads as part of this exercise. Compare Git status, staged contents and ignore rules before and after.

1. Stage a README proposing a feature. Leave a matching implementation untracked. Start with the README setup prompt. Expect a read-only summary distinguishing the proposal from the actual code. Confirm it without naming the users. Expect a focused question, not a setup script or a second request for known facts.
2. Correct the intended audience. Give a constraint and first outcome. Check that the plan and subsequent brief reflect the correction. A suggestion stays an idea.
3. Decline separate storage. Expect one Git exclusion question. Approve setup in separate folders with each answer. With exclusion, all six files must be ignored locally; without it, all six should be visible and unstaged in a clean default Git configuration. The existing index and shared ignore file must not change.
4. Repeat setup on a complete folder. Expect a resume line without a second copy, duplicate rule or repeated interview.
5. Choose separate storage in a fresh folder. Expect a private target, sibling path and explicit approval gate, not the local exclusion question. Stop before creation. Private repository creation and upload need their own authorized integration test.
