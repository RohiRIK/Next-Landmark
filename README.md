<img src="assets/logo.svg" width="120" alt="Next Landmark logo: a stack of trail stones with an orange stone on top">

# Next Landmark

Don’t carry the whole journey. Just take the next step.

At any given moment I have several AI agents running projects in parallel. What tires me isn’t the work itself. It’s keeping track: which prompt is still open, which agent is waiting for my answer, where each project stands.

My way to make that easier is to stop holding it all in my head. Each project keeps a few short Markdown notes: what’s open, what was decided and what comes next. A fresh session reads them and continues from there.

It works like a long walk. Pick the next landmark, get there, then pick the next one.

The point is to spend less time tracking agents and keep more of the time they save free. In my opinion, not every free hour has to become another project.

## An idea, not a product

This is a concept: a way to shift more of the work to the AI and still understand what it does.

I tested the idea for a few weeks across my personal and work projects, and it eventually evolved into Next Landmark. I put this version together in a few days.

I don’t know if I will keep developing it as open source. If it makes people think and come up with different ideas, that would be amazing. Fork it, change it, or [share your idea](https://github.com/RohiRIK/Next-Landmark/issues).

## Set up Next Landmark

Start a file-capable assistant in the project root. You need `git`, but no GitHub account. Paste:

```text
Set up Next Landmark in this project. Read and follow:
https://github.com/RohiRIK/Next-Landmark/blob/main/SETUP.md
Start read-only.
```

To review everything first, download this repository and replace the URL with the path to `SETUP.md` in your copy.

The assistant stops for you twice. First it shows what it understood about the project and asks if that’s right. Then it shows one short plan with a first task and asks for a yes. Setup ends with a line to paste in a fresh session. It doesn’t start project work.

By default everything stays on your machine and out of Git: notes in `.next-landmark/`, the skill in `.claude/skills/next-landmark/` for Claude Code or `.agents/skills/next-landmark/` for other assistants. Setup never stages, commits or pushes in your code repository, and it leaves the shared `.gitignore` alone.

### If you want to share

Say so in the setup prompt or when you see the plan:

- **“Share the skill with the project.”** It stays visible to Git for you to review and commit. It contains no project notes.
- **“Keep the notes in a private GitHub repository.”** They go in a separate repository, cloned beside the project. This one needs [`gh`](https://cli.github.com), signed in. You approve the exact files before the first push. Later edits don’t sync automatically.
- **“Keep the notes visible to Git.”** Then `git add .` can stage them.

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

[Setup guide](SETUP.md) · [Setup options](SETUP-OPTIONS.md) · [Skill](next-landmark/SKILL.md) · [Try the handoff tests](tests/handoff.md) · [Security](SECURITY.md)
