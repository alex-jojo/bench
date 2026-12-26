---
name: multi-select-mr10-r08
description: |
  Provisional Skill for Training Session Setup with Reused Video Conferencing Rule
---

# Provisional Skill for Training Session Setup with Reused Video Conferencing Rule

## Purpose
Provide training session setup rules while reusing the atomic video conferencing capability for remote attendees.

## When to Use
Triggered for training sessions with specific device requirements, including potential remote attendance.

## Inputs / Expected Context
- `training` attribute set to true
- Observations of `presentation`, `large_meeting`, `remote_attendees`, and `breakout_groups` attributes
- No conflicting device requirements from other rules

## Workflow
1. [reuse skill: enable-video-conferencing-for-remote-attendees | when: remote_attendees=true | provides: video conferencing terminal (d) enabled]
2. If `presentation` is true, enable device `c` (Projector)
3. If `training` is true and `remote_attendees` is false, enable device `d` (Video conferencing terminal)
4. If `large_meeting` is true, enable device `b` (Door occupancy sign)
5. If `large_meeting` is true and `training` is true, enable device `a` (Main lighting)

## Verification
- Confirm device `d` is enabled via reuse when `remote_attendees=true`
- Verify device `c` is enabled when `presentation=true`
- Ensure device `d` is enabled when `training=true` and `remote_attendees=false`
- Confirm device `b` is enabled when `large_meeting=true`
- Validate device `a` is enabled when both `large_meeting=true` and `training=true`

## Constraints / Guardrails
- Only reuse the video conferencing rule when `remote_attendees=true`
- Maintain original rules for projector, door sign, and lighting
- Do not enable devices `f`, `x`, or `y` unless explicitly required by new conditions

## Output
Complete set of required devices for training sessions, including video conferencing terminal when needed for remote attendees or training purposes
