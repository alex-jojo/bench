---
name: device-requirements-training-breakout-large
description: |
  Skill for configuring devices in training sessions with breakout groups and large meetings, including remote attendee handling
---

# Device Requirements for Training with Breakout Groups and Large Meetings

## Purpose
Configures room devices for training sessions with breakout groups and large in-person attendance, including remote participation.

## When to Use
- When `training` is true
- When `breakout_groups` is true
- When `large_meeting` is true
- When `remote_attendees` is true (handled via reuse)

## Inputs / Expected Context
- A request indicating a training session with breakout groups and large attendance
- Optional remote participation (`remote_attendees` flag)

## Workflow
1. [reuse skill: video-conferencing-terminal-for-remote-attendees | when: remote_attendees = true | provides: Video Conferencing Terminal (d)]
2. Enable device `a` (Main Lighting) when `large_meeting` is true.
3. Enable device `e` (Lectern Amplification) when `training` is true.
4. Enable device `f` (Shared Whiteboard Link) when `breakout_groups` is true.
5. Enable device `b` (Door Occupancy Sign) when `large_meeting` is true.
6. Exclude devices `c` (Projector) and `x` (Background Music) unless explicitly required by other attributes.
7. Verify the on-list contains only required devices for the current configuration.

## Verification
- Confirm device `d` is enabled via reuse reference when `remote_attendees` is true.
- Ensure other devices (a, e, f, b) are enabled based on their respective attributes.
- Validate no unnecessary devices (c, x) are included.

## Constraints / Guardrails
- Only enables device `d` when `remote_attendees` is explicitly true via the reuse reference.
- Does not override other device rules tied to different attributes (e.g., `training`, `large_meeting`).
- Maintains exclusion of `c` and `x` unless explicitly required by other conditions.
