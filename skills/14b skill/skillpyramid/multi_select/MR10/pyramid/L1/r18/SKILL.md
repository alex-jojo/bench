---
name: multi-select-mr10-r18
description: |
  Provisional Skill for Instance R18 with Reuse Reference
---

# Provisional Skill for Instance R18

## Purpose
Provide device configuration for small-group training sessions with breakout groups and in-person attendance, delegating video conferencing setup to a shared atomic capability.

## When to Use
Triggered for small-group training sessions with breakout groups and in-person attendance (no remote attendees).

## Inputs / Expected Context
- `training = true`
- `breakout_groups = true`
- `remote_attendees = false`
- `large_meeting = false`
- `presentation = false`

## Workflow
1. [reuse skill: enable-video-conferencing-for-remote-attendees | when: remote_attendees = true | provides: Video conferencing terminal (d) activation]
2. Enable device `a` (Main lighting) for all training sessions
3. Enable device `b` (Door occupancy sign) for small-group training sessions

## Verification
- Confirm device `a` and `b` appear in the final on-list
- Verify device `d` is only enabled when `remote_attendees = true` (handled by shared capability)
- Ensure no excluded devices (`x`, `y`, `e`) are enabled

## Constraints / Guardrails
- Only applicable for small-group training sessions with breakout groups
- Does not address large meetings, presentations, or remote attendees
- Device `d` activation is conditionally managed by shared capability

## Output
Room configured with main lighting (a), door occupancy sign (b), and video conferencing terminal (d) activated only when remote attendees are present.
