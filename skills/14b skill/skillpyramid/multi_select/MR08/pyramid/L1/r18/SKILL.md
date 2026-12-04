---
name: multi-select-mr08-r18
description: |
  Provisional Skill for Large Meetings with Breakout Groups (Delegated)
---

# Large Meetings with Breakout Groups (Delegated)  

## Purpose  
Configure devices for large meetings with breakout groups, delegating device `f` handling to a shared capability.  

## When to Use  
When `large_meeting` is true and `breakout_groups` is true.  

## Inputs / Expected Context  
- Observation of `large_meeting: true` and `breakout_groups: true` in booking attributes.  

## Workflow  
1. Confirm `large_meeting` and `breakout_groups` are both true in the current booking.  
2. [reuse skill: breakout-groups-device-f-on | when: breakout_groups is true | provides: device f on]  
3. Ensure device `c` is off (explicitly handled in this skill).  
4. Ensure device `d` is on (explicitly handled in this skill).  
5. Confirm device `f` is on in the final on-list (ensured via reuse).  

## Verification  
- Device `c` must be off, `d` must be on, and `f` must be on in the final on-list.  
- Task success depends on all three conditions being met.  

## Constraints / Guardrails  
- Uses `breakout-groups-device-f-on` for device `f` when `breakout_groups` is true.  
- Explicitly manages `c` (off) and `d` (on) independently of the reused skill.  
- Fails if `c` is on or `d` is off, even if `f` is correctly managed.  

## Output  
Final on-list includes `d` and `f` (via reuse), excludes `c`, for large meetings with breakout groups.
