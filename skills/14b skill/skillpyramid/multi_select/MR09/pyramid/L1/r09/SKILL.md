---
name: multi-select-mr09-r09
description: |
  Provisional Skill for Instance R09 with Reused Video Conferencing Logic
---

# Provisional Skill for Instance R09

## Purpose
Provision devices for a training session with presentation, in-person attendees, and no breakout groups, reusing shared video conferencing logic.

## When to Use
Triggered when:
- `training = true`  
- `presentation = true`  
- `remote_attendees = false`  
- `breakout_groups = false`  
- `small_meeting = true`  

## Inputs / Expected Context
- Observation of `training = true`, `presentation = true`, `remote_attendees = false`, `breakout_groups = false`, and `small_meeting = true` in the booking request

## Workflow
1. Enable **a (Main lighting)** and **b (Door occupancy sign)** as baseline requirements for in-person meetings.
2. Enable **c (Projector)** and **e (Lectern amplification)** to support the presentation (`presentation = true`).
3. [reuse skill: enable-video-conferencing-when-remote | when: `remote_attendees = true` | provides: Enable device `d` for remote attendees]
4. Confirm readiness with all required devices enabled.

## Verification
- Confirm device `d` is enabled only when `remote_attendees = true` (not applicable in this scenario).
- Verify `c` and `e` are enabled for the presentation.
- Ensure `a` and `b` are enabled for in-person baseline requirements.

## Constraints / Guardrails
- Only applies to meetings with `training = true` and `presentation = true`.
- Does not require device `d` when `remote_attendees = false`.
- Assumes `a` and `b` are venue-wide defaults for in-person meetings.

## Output
Devices `a`, `b`, `c`, and `e` enabled for a training session with presentation, with device `d` conditionally enabled via reused logic if `remote_attendees = true`.
