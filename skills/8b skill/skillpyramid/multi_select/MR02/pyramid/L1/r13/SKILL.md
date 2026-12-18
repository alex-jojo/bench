---
name: multi-select-mr02-r13
description: |
  Skill: Device Requirements for Training with Breakout Groups and No Presentation
---

# Device Requirements for Training with Breakout Groups and No Presentation

## Purpose
Configures essential devices for training sessions with breakout groups and no presentation, including main lighting and door occupancy sign.

## When to Use
- When `training = true`
- When `presentation = false`
- When `remote_attendees = false`
- When `breakout_groups = true`

## Inputs / Expected Context
- Session type (`training` boolean)
- Presentation status (`presentation` boolean)
- Attendance mode (`remote_attendees` boolean)
- Group configuration (`breakout_groups` boolean)

## Workflow
1. [reuse skill: main-lighting-required | when: training = true | provides: Main lighting (a)]  
2. Enable device `b` (Door occupancy sign) for in-person attendance  
3. No other devices are required for this configuration  

## Verification
- Confirm device `a` (Main lighting) is enabled via reuse  
- Confirm device `b` (Door occupancy sign) is enabled in the on-list  
- No reward is given for enabling other devices  

## Constraints / Guardrails
- Relies on `main-lighting-required` for lighting activation  
- Only applies to in-person training sessions with breakout groups  
- Excludes projector and whiteboard link due to absence of presentation  
- Must be combined with other skills for full device setup  

## Output
- Main lighting (a) enabled via reuse  
- Door occupancy sign (b) enabled for in-person attendance
