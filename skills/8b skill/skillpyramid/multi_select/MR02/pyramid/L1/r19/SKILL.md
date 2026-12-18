---
name: multi-select-mr02-r19
description: |
  Skill: Device Selection for Training with Remote Attendees, Presentation, and Breakout Groups with Main Lighting
---

# Device Selection for Training with Remote Attendees, Presentation, and Breakout Groups with Main Lighting

## Purpose
Selects devices for training sessions with remote attendees, presentations, and breakout groups, leveraging shared lighting requirements.

## When to Use
- When `training = true`  
- When `remote_attendees = true`  
- When `presentation = true`  
- When `breakout_groups = true`  
- When `large_meeting = false`  

## Inputs / Expected Context
- Session type (`training` boolean)  
- Attendance mode (`remote_attendees` boolean)  
- Presentation status (`presentation` boolean)  
- Group structure (`breakout_groups` boolean)  
- Meeting size (`large_meeting` boolean)  

## Workflow
1. [reuse skill: main-lighting-required | when: training = true or remote_attendees = true | provides: Main lighting (a)]  
2. Enable device `c` (Projector) for `presentation = true` and `training = true`  
3. Enable device `d` (Video conferencing terminal) for `remote_attendees = true` and `training = true`  
4. Enable device `f` (Shared whiteboard link) for `breakout_groups = true` and `training = true`  
5. Exclude device `b` (Door occupancy sign) as its inclusion caused task failure in trajectory R19  

## Verification
- Confirm device `a` (Main lighting) is enabled via the reused skill  
- Confirm devices `c`, `d`, and `f` are enabled in the on-list  
- Ensure device `b` is not included  

## Constraints / Guardrails
- Only applies to non-large meetings (`large_meeting = false`)  
- Requires explicit reuse of `main-lighting-required` for lighting activation  
- Excludes `b` in scenarios with remote attendance and training  
- Must combine with other skills for complete device setups  

## Output
- Devices `a`, `c`, `d`, and `f` enabled for training sessions with remote attendees, presentations, and breakout groups
