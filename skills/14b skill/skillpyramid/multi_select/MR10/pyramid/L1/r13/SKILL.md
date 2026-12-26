---
name: multi-select-mr10-r13
description: |
  Provisional Skill for Instance R13 with video conferencing reuse
---

# Provisional Skill for Instance R13

## Purpose
Provide configuration for bookings with training, remote attendees, and presentations, delegating video conferencing setup to a shared atomic skill.

## When to Use
Triggered for bookings with `training = true`, `remote_attendees = true`, and `presentation = true`.

## Inputs / Expected Context
- Observation of `training = true` and `remote_attendees = true`
- Presentation confirmation (`presentation = true`)
- No conflicting attributes (e.g., `breakout_groups`)

## Workflow
1. Enable device `e` (Lectern amplification) using `enable_device("e")`  
2. [reuse skill: enable-video-conferencing-for-remote-attendees | when: remote_attendees = true | provides: Video conferencing terminal (d) enabled]  
3. Enable device `b` (Door occupancy sign) using `enable_device("b")`  
4. Enable device `c` (Projector) using `enable_device("c")`  
5. Enable device `a` (Main lighting) using `enable_device("a")`

## Verification
- Confirm devices `e`, `b`, `c`, `a`, and `d` appear in the final on-list  
- Ensure device `x` (Background music) is excluded  
- Validate task success with all required devices enabled

## Constraints / Guardrails
- Only applicable for `training = true` and `remote_attendees = true`  
- Requires `presentation = true` for projector/lighting inclusion  
- Excludes `x` (Background music) based on historical reward data  

## Output
Room configuration with lectern amplification, door occupancy sign, projector, main lighting, and video conferencing terminal enabled for training sessions with remote attendees
