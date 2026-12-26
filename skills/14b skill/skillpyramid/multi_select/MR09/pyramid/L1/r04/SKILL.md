---
name: multi-select-mr09-r04
description: |
  Provisional Skill: Device Configuration for Large Meetings with Remote Attendees and Breakout Groups (delegates video conferencing setup)
---

# Device Configuration for Large Meetings with Remote Attendees and Breakout Groups

## Purpose
Configure devices for large meetings with remote attendees and breakout groups by enabling required terminals, signs, and lighting while delegating video conferencing activation to a shared skill.

## When to Use
Triggered when:
- **large_meeting** = true
- **remote_attendees** = true
- **breakout_groups** = true
- **presentation** = false
- **training** = false

## Inputs / Expected Context
- Observation of `large_meeting: true`, `remote_attendees: true`, `breakout_groups: true`, `presentation: false`, and `training: false` in the booking request

## Workflow
1. [reuse skill: enable-video-conferencing-when-remote | when: remote_attendees is true | provides: enables video conferencing terminal (d)]
2. Enable device `f` (Shared whiteboard link) for breakout groups (reward +1)
3. Enable device `b` (Door occupancy sign) for large meetings (reward +1)
4. Enable device `a` (Main lighting) for general use in large meetings (reward +1)

## Verification
Confirm:
- Video conferencing terminal (d) is enabled via reuse reference when `remote_attendees` = true
- Shared whiteboard link (f), door occupancy sign (b), and main lighting (a) are enabled (each with +1 reward)
- Background music (x) remains disabled (no reward for enabling)

## Constraints / Guardrails
- Only applicable when all conditions (`large_meeting`, `remote_attendees`, `breakout_groups`) are explicitly true
- Does not apply to meetings without remote attendees or without breakout groups
- Does not require additional devices beyond those explicitly listed

## Output
Room configuration with:
- Video conferencing terminal (d) enabled via reuse
- Shared whiteboard link (f), door occupancy sign (b), and main lighting (a) enabled
- Background music (x) disabled
