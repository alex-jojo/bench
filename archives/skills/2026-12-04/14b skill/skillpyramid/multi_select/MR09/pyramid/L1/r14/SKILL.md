---
name: multi-select-mr09-r14
description: |
  Provisional Skill for Room Setup with Breakout Groups Delegation
---

# Provisional Skill for Room Setup  

## Purpose  
Ensure device y is on when `remote_attendees` is true, and delegate breakout group configuration to a shared skill when applicable.  

## When to Use  
Triggered when `remote_attendees` is true or `breakout_groups` is true in the booking attributes.  

## Inputs / Expected Context  
- Current device states (on-list)  
- Booking attributes: `remote_attendees`, `breakout_groups`  

## Workflow  
1. If `remote_attendees` is true:  
   - Set device **y** to **on** (based on episode R14 failure when y was off).  
2. If `breakout_groups` is true:  
   [reuse skill: breakout-groups-configuration | when: breakout_groups=true | provides: configure devices a, b, d, x]  
3. Verify all adjustments using `ready()`.  

## Verification  
- Confirm device **y** is on when `remote_attendees` is true.  
- Confirm devices a and b are on, and d and x are off when `breakout_groups` is true.  
- Use `ready()` to finalize configuration.  

## Constraints / Guardrails  
- This rule is provisional and derived from limited testing.  
- Only applies to `remote_attendees` and `breakout_groups` attributes.  
- Does not account for interactions with other attributes like `training` or `large_meeting`.  

## Output  
Device y is on if `remote_attendees` is true, and breakout group devices are configured if `breakout_groups` is true.
