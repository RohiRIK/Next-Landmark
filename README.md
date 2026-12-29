<img src="assets/logo.svg" width="120" alt="Next Landmark logo: a stack of trail stones with an orange stone on top">

# Next Landmark

Don’t carry the whole journey. Just take the next step.

The idea comes from military marches. Pick the next landmark. Walk to it. From there, pick the next one.

Part of AI fatigue is having to explain the same project to a fresh session. Which decision still holds? Where did the last attempt fail? Next Landmark gives the next session a short Markdown handoff instead of a chat transcript.

## An idea, not a product

This is a concept: a way to shift more of the work to the AI and still understand what it does.

I tested the idea for a few weeks across my personal and work projects, and it eventually evolved into Next Landmark. I put this version together in a few days.

I don’t know if I will keep developing it as open source. If it makes people think and come up with different ideas, that would be amazing. Fork it, change it, or [share your idea](https://github.com/RohiRIK/Next-Landmark/issues).

## Set up Next Landmark

Start a file-capable assistant in the project root. For GitHub setup, use an assistant with authenticated `gh` access. Paste:

```text
Set up Next Landmark in this project. Read and follow:
https://github.com/RohiRIK/Next-Landmark/blob/main/SETUP.md
Start read-only and ask one question at a time.
```

Without `gh`, replace the URL with the path to `SETUP.md` in a reviewed local copy. Use that copy throughout.

The assistant checks its understanding of the project with you. Review both folders, exclusions and any upload before approving writes. Setup returns a resume line with the actual paths. It doesn’t start project work.

## Choose what to share

In a Git project, decide separately for the notes and the skill.

**Notes:** Keep them in `.next-landmark/` or in a private GitHub repository cloned beside the project. For local notes, choose whether to exclude them on this machine. Without an exclusion, `git add .` can stage them.

**Skill:** Install it in `.claude/skills/next-landmark/` for Claude Code or `.agents/skills/next-landmark/` for Codex or manual use. Leave it visible to Git for later review and commit, or exclude just that skill locally.

For example, share the skill with the team by committing it after review. Keep personal task notes in a separate private repository. The skill contains no project notes.

Setup never stages, commits or pushes in the code repository. It leaves the shared `.gitignore` alone. Only an explicitly approved new private notes repository gets an initial commit and push. Later edits don’t sync automatically.

## Daily use

In a fresh session, use the paths from the resume line. Replace “Continue the agreed work” with the request you want.

| Request | Where the assistant stops |
| --- | --- |
| “What’s next?” or “What needs me?” | Answers without writing. |
| “What changed?” | Explains the project. Saves only on request. |
| “I have an idea.” “Later.” “That’s not what I meant.” | Records the idea, deferral or correction without starting work. |
| “Continue.” | Resumes one authorized task or reports what blocks it. |
| “Check the export.” | Verifies the requested result or says what remains unchecked. |
| “Pause here.” | Saves a checkpoint and stops. |
| “Recover the interrupted task.” | Reconciles the notes with the work. Waits for permission to continue. |

## Try the interrupted export check

The second name, `Cedar, West`, contains a comma. The handoff explains why splitting the row on every comma failed.

Review `next-landmark/` and `examples/export/`. Put both in a disposable copy, preserving those paths. Start a file-capable assistant at the copy’s root and paste:

> Read `next-landmark/SKILL.md`. Use `examples/export/` as the notes and work folder. Verify the local sample; update only its task and index. No external actions. Continue.

Expected: the agent confirms both rows match, including the comma in the second name, and leaves no active task. Try changing `West` to `East` in a fresh copy of the CSV. The task should stay open.

## Limits

Next Landmark is an unsupported reference skill, not a sandbox. The idea has had weeks of use, but this packaged version is new, so expect rough edges. Use one writer per notes folder. Git exclusions don’t control access. Keep secrets out of notes. Notes never grant permission.

Daily use doesn’t install files, sync notes or change Git settings. To stop, remove any standing instruction to use Next Landmark and keep the notes.

## See also

[Setup guide](SETUP.md) · [Skill](next-landmark/SKILL.md) · [Try the handoff tests](tests/handoff.md) · [Security](SECURITY.md)
