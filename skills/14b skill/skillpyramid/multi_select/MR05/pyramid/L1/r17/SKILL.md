---
name: multi-select-mr05-r17
description: |
  Provisional Skill for Training Session Setup with Lighting Reuse
---

# Provisional Skill for Training Session Setup with Lighting Reuse

## Purpose
Provisionally enable training-specific devices while reusing core lighting/occupancy setup for large meetings

## When to Use
Triggered when:
- `training = true` AND 
- (`presentation = true` OR `remote_attendees = true` OR `breakout_groups = true` OR `large_meeting = true`)

## Inputs / Expected Context
- Observation of `training = true`
- Observation of at least one of: `presentation`, `remote_attendees`, `breakout_groups`, or `large_meeting` being true
- No explicit override for lighting/occupancy requirements

## Workflow
1. [reuse skill: enable-main-lighting-and-door-occupancy-for-large-meetings | when: large_meeting=true | provides: core lighting/occupancy setup]
2. If `presentation = true`, enable device `c` (Projector)
3. If `remote_attendees = true`, enable device `d` (Video conferencing terminal)
4. If `training = true`, enable device `e` (Lectern amplification)
5. If `breakout_groups = true`, enable device `f` (Shared whiteboard link)
6. Confirm all required devices are on the list before final submission

## Verification
- Devices `a` and `b` must be present if `large_meeting = true` (via reuse)
- Devices `c`, `d`, `e`, and `f` must be present based on their respective attributes
- No reward is given for enabling these devices if their triggering conditions are false
- Final on-list must match exactly the required devices

## Constraints / Guardrails
- Only applies when `training = true`
- Requires at least one of: `presentation`, `remote_attendees`, `breakout_groups`, or `large_meeting` to be true
- Cannot be used as a standalone solution for meetings with other specific requirements
- Does not consider `large_meeting` for device selection beyond the shared part reuse

## Output
Devices enabled based on:
- Core lighting/occupancy setup (a,b) if large_meeting=true
- Projector (c) if presentation=true
- Video conferencing terminal (d) if remote_attendees=true
- Lectern amplification (e) if training=true
- Shared whiteboard link (f) if breakout_groups=true
