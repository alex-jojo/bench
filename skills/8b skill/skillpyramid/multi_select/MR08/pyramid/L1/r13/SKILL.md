---
name: multi-select-mr08-r13
description: |
  Device Requirements for Large Meetings with Remote Attendees, Presentations, and Breakout Groups
---

# Device Requirements for Large Meetings with Remote Attendees, Presentations, and Breakout Groups

## Purpose
Configures room devices for large meetings with remote attendees, presentations, and breakout groups by combining task-specific rules with reusable components.

## When to Use
- When `large_meeting`, `remote_attendees`, `presentation`, and `breakout_groups` are all true.

## Inputs / Expected Context
- A request indicating a large meeting (`large_meeting = true`), remote attendees (`remote_attendees = true`), presentation (`presentation = true`), and breakout groups (`breakout_groups = true`).

## Workflow
1. [reuse skill: video-conferencing-terminal-for-remote-attendees | when: remote_attendees = true | provides: video conferencing terminal (d)]
2. Enable **Projector (c)** when `presentation = true`.
3. Enable **Shared whiteboard link (f)** when `breakout_groups = true`.
4. Enable **Main lighting (a)** for `large_meeting = true` (ensures visibility for all attendees).
5. Enable **Lectern amplification (e)** for `presentation = true` (amplifies speaker audio).
6. Enable **Door occupancy sign (b)** for `large_meeting = true` (indicates room usage).

## Verification
- Confirm devices **a, b, c, d, e, f** are enabled in the on-list when all conditions (`large_meeting`, `remote_attendees`, `presentation`, `breakout_groups`) are true.
- Ensure no extraneous devices are enabled.

## Constraints / Guardrails
- Only applies to the specified combination of conditions (`large_meeting`, `remote_attendees`, `presentation`, `breakout_groups`).
- Does not override other device rules tied to different attributes (e.g., `training`).

## Output
- Devices **a, b, c, d, e, f** are enabled, confirming readiness for a large meeting with remote attendees, presentations, and breakout groups.
