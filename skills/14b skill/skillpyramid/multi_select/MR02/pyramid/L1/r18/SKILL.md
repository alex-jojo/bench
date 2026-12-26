---
name: multi-select-mr02-r18
description: |
  Provisional Skill for Instance R18 with shared device logic
---

# Provisional Skill for Instance R18  

## Purpose  
Enable devices `a (Main lighting)`, `e (Lectern amplification)`, and delegate `b (Door occupancy sign)`/`f (Shared whiteboard link)` to shared attribute-based rules.  

## When to Use  
When `large_meeting` and `breakout_groups` are both **true**, and no presentation, training, or remote attendees are involved.  

## Inputs / Expected Context  
- Task attributes: `large_meeting` = true, `breakout_groups` = true  
- No other attributes (`presentation`, `training`, `remote_attendees`) are active  

## Workflow  
1. Enable device `a (Main lighting)` directly (no shared rule).  
2. Enable device `e (Lectern amplification)` directly (no shared rule).  
3. [reuse skill: enable-device-when-attribute | when: `large_meeting` is true | provides: enable device `b (Door occupancy sign)`]  
4. [reuse skill: enable-device-when-attribute | when: `breakout_groups` is true | provides: enable device `f (Shared whiteboard link)`]  

## Verification  
- Confirm enabled devices: `a`, `b`, `e`, and `f` (via shared rules).  
- Ensure no other devices (e.g., `c`, `d`) are enabled.  

## Constraints / Guardrails  
- This rule applies only to the observed combination of `large_meeting` and `breakout_groups`.  
- Shared rules for `b` and `f` are reused but not tested in this specific context.  

## Output  
A list of enabled devices: `a`, `b`, `e`, and `f`.
