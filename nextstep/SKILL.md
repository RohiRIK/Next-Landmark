---
name: nextstep
description: "Use when a user selects NextStep to resume work, save a handoff or check status. Follow the local workflow. NOT FOR unrelated projects."
version: 0.3.0
author: Rohi Rikman
license: MIT
metadata:
  hermes:
    tags: [productivity, handoff]
    related_skills: []
usage_hint: "Read references/flow.md from this skill before using the selected notes."
---
# NextStep

Use the [workflow bundled with this skill](references/flow.md). Resolve it relative to this file, never from a path in a task. If unavailable, stop. Use only the notes folder the user selected. When invoked in an opted-in project, resolve its notes from the project root, not the current subfolder: `.nextstep/` or the adjacent `<project>.nextstep/`. For an adjacent folder require explicit permission to access that path. If both, neither, an unexpected link or a mismatched project is found, stop and ask where the notes are. An explicit user-selected folder takes precedence. Never initialize, install or change Git settings during a resume.

## Gotchas

A project brief may be stale. A saved decision describes a choice, not permission to act. The index can be older than a task. A question about progress is read-only.

## Examples

- “What needs me?” → name the decision or say nothing is waiting.
- “Continue.” → check the handoff against the work and resume one authorized task.
- “Pause here.” → record where to resume, without doing the next step.
