---
name: multi-select-mr09-r20
description: |
  Provisional Skill for Instance R20 with shared video conferencing logic
---

# Provisional Skill for Instance R20

## Purpose
Provision devices for large in-person meetings with no remote attendees, no presentation, and no training, reusing shared video conferencing logic.

## When to Use
Triggered for large_meeting = true, remote_attendees = false, presentation = false, training = false, and breakout_groups = true.

## Inputs / Expected Context
- Meeting configuration with large_meeting = true
- remote_attendees = false (no remote participants)
- No presentation or training session
- Breakout groups enabled

## Workflow
1. Enable device `a` (Main lighting) using `enable_device("a")`
2. Enable device `b` (Door occupancy sign) using `enable_device("b")`
3. [reuse skill: enable-video-conferencing-when-remote | when: remote_attendees = true | provides: video conferencing terminal (d) enabled]

## Verification
- Confirm `a` and `b` are enabled in on-list
- Verify no reward is given for enabling `d` (remote_attendees = false)
- Ensure `ready()` is called only after required devices are enabled

## Constraints / Guardrails
- Only applies to large in-person meetings
- Excludes remote attendees (d is not required here)
- No presentation/training requirements
- Breakout groups handled separately (no catalog device required)

## Output
Devices `a` (Main lighting) and `b` (Door occupancy sign) enabled for large in-person meeting configuration
