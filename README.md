# NextStep

Don’t carry the whole journey. Just take the next step.

The idea comes from military marches. Pick the next landmark. Walk to it. From there, pick the next one.

Part of AI fatigue is having to explain the same project to a fresh session. Which decision still holds? Where did the last attempt fail? NextStep gives the next session a short Markdown handoff instead of a chat transcript.

## Set up NextStep for your project

Start a file-capable assistant in your project root. Paste this prompt. For this private repository, use an assistant with authenticated GitHub access (`gh` works).

```text
Set up NextStep in this project. Read and follow:
https://github.com/RohiRIK/nextstep/blob/c14be3720831f7d433db5b3a81eac9276bca1c83/SETUP.md
Use this revision throughout. Start read-only and ask one question at a time.
```

Without `gh`, point the assistant to `SETUP.md` in a reviewed local copy of NextStep and ask it to use that copy throughout.

The assistant reads the project, checks its understanding with you and asks about gaps one question at a time. For an empty project, it starts with who it’s for and what should work first.

The agent installs the skill in this project only: `.claude/skills/nextstep/` for Claude Code or `.agents/skills/nextstep/` for Codex and the manual fallback. In Git it excludes just that skill locally, regardless of where you keep notes. It never edits the shared `.gitignore`.

Keep notes in `.nextstep/` or in a separate private GitHub repository cloned beside the project. For local notes in a Git project, choose whether to exclude them on this machine. Otherwise, `git add .` could include them. Review the plan before approving any writes or uploads. Setup doesn’t start project work.

If the existing layout and Git settings check out, the assistant returns the resume line without repeating questions or rewriting files. If setup is incomplete, it asks before making repairs.

To continue in a fresh session, paste the resume line from setup. It includes the actual skill and notes paths.

## Six principles

1. Work on one authorized task at a time.
2. Check the work itself. Notes can be stale.
3. Keep settled decisions until their reasons change.
4. Record failed attempts so the next session knows what to avoid.
5. Define what counts as done. Leave the task open without evidence.
6. End with one concrete next action, or say there’s none.

## Try the interrupted export check

The second name, `Cedar, West`, contains a comma. The handoff explains why splitting the row on every comma failed.

Review `nextstep/` and `examples/export/`. Put both in a disposable copy, preserving those paths. Start a file-capable assistant at the copy’s root and paste:

> Read `nextstep/SKILL.md`. Use `examples/export/` as the notes and work folder. Verify the local sample; update only its task and index. No external actions. Continue.

Expected: the agent confirms both rows match, including the comma in the second name, and leaves no active task. Try changing `West` to `East` in a fresh copy of the CSV. The task should stay open.

## Limits

This is an unsupported reference. To stop, remove any standing instruction to use NextStep and keep your notes. Separate storage does not automatically sync future edits.

Use one writer per folder. The workflow can’t enforce access limits. Notes never grant permission. Keep secrets out.

## See also

[Setup guide](SETUP.md) · [Try the handoff tests](tests/handoff.md) · [Security](SECURITY.md)
