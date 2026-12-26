---
name: multi-select-mr10-r17
description: |
  Provisional Skill for Instance R17 with video conferencing reuse
---

# Provisional Skill for Instance R17

## Purpose
Configure room for training sessions with remote attendees, large groups, and no breakout groups while delegating video conferencing setup to a shared capability

## When to Use
Triggered for training sessions with remote attendees, large group size, and no breakout groups

## Inputs / Expected Context
- Observation of `training = true`, `remote_attendees = true`, `large_meeting = true`, `breakout_groups = false`
- No conflicting attributes (e.g., `presentation`)

## Workflow
1. [reuse skill: enable-video-conferencing-for-remote-attendees | when: remote_attendees = true | provides: Video conferencing terminal (d) enabled]
2. Enable device `e` (Lectern amplification) using `enable_device("e")`
3. Enable device `b` (Door occupancy sign) using `enable_device("b")`

## Verification
- Confirm devices `e` and `b` appear in the final on-list
- Ensure device `d` is enabled through the reused skill
- No other devices should be enabled for this configuration

## Constraints / Guardrails
- Only applicable for training sessions with remote attendees
- Requires explicit confirmation of `large_meeting = true` and `breakout_groups = false`
- Does not consider `presentation` attribute which may affect device requirements

## Output
Room configured with video conferencing terminal (d), lectern amplification (e), and door occupancy sign (b) for training sessions with remote attendees
