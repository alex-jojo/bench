---
name: multi-select-mr10-r15
description: |
  Ensures device states for training sessions, including reuse of shared breakout group configuration
---

## Purpose
Enforce device states for training sessions, including reuse of shared breakout group configuration.

## When to Use
- `training` is true  
- `remote_attendees` is true  
- `large_meeting` is false and `breakout_groups` is false  

## Inputs / Expected Context
- Booking attributes: `training: true`, `remote_attendees: true`, `large_meeting: false`, `breakout_groups: false`  
- Initial device states may vary  

## Workflow
1. [reuse skill: activate-a-b-deactivate-y | when: `training` and `breakout_groups` are true | provides: activate 'a' and 'b', deactivate 'y']  
2. Turn on device **e** if it is off  
3. Keep device **x** on if it is off  
4. Leave device **d** on if `large_meeting` is false and `breakout_groups` is false  

## Verification
- Confirm `a` and `b` are on (via shared skill)  
- Confirm `y` is off (via shared skill)  
- Confirm `e` is on  
- Confirm `x` is on  
- Confirm `d` is on if `large_meeting` is false and `breakout_groups` is false  

## Constraints / Guardrails
- Only applies when `training` is true  
- Does not modify devices outside specified conditions  
- Preserves existing rules for other attribute combinations
