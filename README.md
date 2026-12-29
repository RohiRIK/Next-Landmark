# NextStep

Don’t carry the whole journey. Just take the next step.

The idea comes from military marches. Pick the next landmark. Walk to it. From there, pick the next one.

Part of AI fatigue is having to explain the same project to a fresh session. Which decision still holds? Where did the last attempt fail? NextStep gives the next session a short Markdown handoff instead of a chat transcript.

This private prototype is a standalone, unsupported reference.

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

## Use it on a project

Copy the contents of `templates/` into a private notes folder. Fill in `tasks/001.md`, mark it `ready` when agreed, and list it in `NEXT.md`. Keep decisions and their reasons in `decisions.md`.

Opt in explicitly. Point the assistant to the skill and notes folder, name the project boundary and say what it may change. Give each fresh session those pointers and current permissions. To stop, tell the assistant to stop using NextStep and remove any standing pointer. Keep the notes.

## Limits

Use one writer per folder. The workflow can’t enforce access limits. Notes never grant permission. Keep secrets out.

## See also

[Try the handoff tests](tests/handoff.md) · [Security](SECURITY.md)
