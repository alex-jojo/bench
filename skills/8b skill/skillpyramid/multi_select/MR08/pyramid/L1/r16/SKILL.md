---
name: multi-select-mr08-r16
description: |
  Skill for training sessions with breakout groups and no remote attendees, using reusable video conferencing terminal logic
---

# Multi-Select MR08-R16: Training with Breakout Groups (No Remote Attendees)

## Purpose
Configures the room for training sessions with breakout groups when no remote attendees are present, leveraging reusable video conferencing terminal logic.

## When to Use
- When **training** is true (training session).
- When **breakout_groups** is true (split into smaller groups).
- When **remote_attendees** is false (all attendees in person).
- When **large_meeting** is false (small group).

## Inputs / Expected Context
- A request indicating a training session with breakout groups and no remote attendees.
- Attributes: `training = true`, `breakout_groups = true`, `remote_attendees = false`, `large_meeting = false`.

## Workflow
1. [reuse skill: video-conferencing-terminal-for-remote-attendees | when: remote_attendees = true | provides: enables video conferencing terminal]  
   *(Conditionally reuses the shared atomic capability, which remains inactive when remote_attendees = false)*
2. Always enable device `a` (Main lighting) as it is always required.
3. If `presentation` is true, enable device `c` (Projector) to support the presentation.
4. Enable device `e` (Lectern amplification) to ensure audio clarity for in-person training.
5. If `breakout_groups` is true, enable device `f` (Shared whiteboard link) to facilitate collaboration during breakout groups.

## Verification
- Confirm device `a` is enabled in all cases.
- Confirm device `d` (Video Conferencing Terminal) is **not** enabled, as `remote_attendees = false` triggers the reuse skill's conditional exclusion.
- Confirm devices `c`, `e`, and `f` are enabled based on their respective attributes.
- Ensure no other devices are enabled beyond the required set.

## Constraints / Guardrails
- The reuse skill only activates when `remote_attendees = true`, ensuring no unintended activation in this context.
- Overrides local device rules only for the shared atomic capability (device `d`).
- Maintains distinct task-specific logic for breakout groups and in-person training.

## Output
- Devices `a`, `c`, `e`, and `f` are enabled, confirming readiness for training with breakout groups and no remote attendees.
