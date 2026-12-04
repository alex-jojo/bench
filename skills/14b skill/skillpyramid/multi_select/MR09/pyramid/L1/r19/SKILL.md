---
name: multi-select-mr09-r19
description: |
  Provisional Skill for Booking R19 with breakout-groups delegation
---

# Provisional Skill for Booking R19  

## Purpose  
Configure room devices for booking R19, delegating breakout group setup to a shared atomic skill while applying task-specific rules for remote attendees and large meetings.  

## When to Use  
Triggered for booking R19 when `remote_attendees` or `large_meeting` attributes are true, and when `breakout_groups` requires special device configuration.  

## Inputs / Expected Context  
- Current device states (on-list)  
- Booking attributes: `remote_attendees`, `large_meeting`, `breakout_groups`  

## Workflow  
1. [reuse skill: breakout-groups-configuration | when: breakout_groups=true | provides: breakout group device configuration]  
2. If `remote_attendees` is true, ensure device `a` is **on** (reward: 1 if toggled correctly).  
3. If `large_meeting` is true, ensure devices `f` and `y` are **on** (failure likely occurs if these are turned off).  
4. Verify all device states match the target configuration using `ready()`.  

## Verification  
- Confirm breakout group devices (a, b, d, x) are configured via reuse reference.  
- Ensure `a` is on for `remote_attendees` and `f`/`y` are on for `large_meeting`.  
- Use `ready()` only when all conditions are met.  

## Constraints / Guardrails  
- Breakout group configuration is strictly delegated to `breakout-groups-configuration`.  
- `remote_attendees` and `large_meeting` rules are task-specific and not handled by the shared skill.  
- Failure to maintain `f`/`y` on during `large_meeting` will result in task failure.  

## Output  
Devices a, b, d, x configured per breakout_groups; devices a, f, y on if `remote_attendees` or `large_meeting` is true. Room marked as ready when all conditions are satisfied.
