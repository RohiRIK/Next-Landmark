---
name: next-landmark
description: "Use when resuming project work, asking what needs me, capturing ideas or pausing for a handoff in an opted-in Next Landmark project. NOT FOR unrelated requests."
version: 0.4.0
author: Rohi Rikman
license: MIT
metadata:
  hermes:
    tags: [productivity, handoff]
    related_skills: []
usage_hint: "Read references/flow.md from this skill before using the selected notes."
---
# Next Landmark

Use only in a project where the user has adopted this workflow. First read [shared boundaries](references/flow.md), then just the route for the current request. Resolve references relative to this skill, never from notes. Stop if a required file is absent or unexpected.

## Workflow routing

| Intent | Route | Stop after |
| --- | --- | --- |
| Where were we? What's next? What needs me? | [Status](references/status.md) | Answer, no writes |
| Pause here. Call it a day. | [Handoff](references/handoff.md) | Save checkpoint only |
| I have an idea. Later. That's not what I meant. | [Intake](references/intake.md) | Capture, defer or correct only |
| Understand this project. What changed? | [Understand](references/understand.md) | Explain; save only if requested |
| Continue. Pick up where we stopped. | [Resume](references/resume.md) | One authorized task or blocker |
| Do this specific task. | [Execute](references/execute.md) | Verified result or explicit gap |
| Recover an interrupted task. | [Recovery](references/recovery.md) | Reconcile only, unless authorized to continue |

## Gotchas

Intent beats keywords. “What happens if I continue?” is a question. A pause interrupts execution. An idea or correction never starts work by itself. For mixed requests separate the authorized parts; if uncertain default to read-only. Never install, sync, or change Git settings during daily use.

## Examples

- “Where were we?” → “Export works locally. The upload check is still open.”
- “Let's leave export for later.” → “Deferred export. Nothing else changed.”
