---
name: multi-select-mr02-r08
description: |
  Skill: Device Requirements for Training with Large Group and Remote Attendees (with lighting reuse)
---

# Device Requirements for Training with Large Group and Remote Attendees

## Purpose
Configures essential devices for training sessions with large groups and remote attendees, reusing main lighting activation logic.

## When to Use
- When `training` is true  
- When `large_meeting` is true  
- When `remote_attendees` is true  
- When `presentation` is false  
- When `breakout_groups` is false  

## Inputs / Expected Context
- Meeting size (`large_meeting` boolean)  
- Session type (`training` boolean)  
- Attendance mode (`remote_attendees` boolean)  
- Presentation status (`presentation` boolean)  
- Group structure (`breakout_groups` boolean)  

## Workflow
1. [reuse skill: main-lighting-required | when: training or large_meeting or remote_attendees | provides: main lighting]  
2. Enable device `e` (Lectern amplification) when `training` is true.  
3. Enable device `b` (Door occupancy sign) when `large_meeting` or `remote_attendees` is true.  
4. Enable device `d` (Video conferencing terminal) when `remote_attendees` is true.  

## Verification
- Confirm device `a` (Main lighting) is enabled via the reused skill  
- Confirm devices `e`, `b`, and `d` are enabled in the on-list  
- No reward is given for enabling other devices  

## Constraints / Guardrails
- Only applies to the specified meeting contexts  
- Does not handle lighting requirements for small meetings or non-training sessions  
- Must be combined with other skills for complete device setups  
- Relies on `main-lighting-required` to ensure visibility through device `a`  

## Output
- Main lighting (a), Lectern amplification (e), Door occupancy sign (b), and Video conferencing terminal (d) enabled for training with large groups and remote attendees
