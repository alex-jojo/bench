---
name: multi-select-mr09-r20
description: |
  Provisional Skill for Instance R20 with breakout-groups configuration reuse
---

# Provisional Skill for Instance R20  

## Purpose  
Apply specific device configuration rules for bookings with presentation, remote attendees, training, and breakout groups, reusing breakout-group configuration logic.  

## When to Use  
Triggered when booking has:  
- `presentation=true`  
- `remote_attendees=true`  
- `training=true`  
- `breakout_groups=true`  
- `large_meeting=false`  

## Inputs / Expected Context  
- Current device states (on-list)  
- Booking attributes including `presentation`, `remote_attendees`, `training`, `breakout_groups`, and `large_meeting`  

## Workflow  
1. Check if booking matches exact attribute combination:  
   - `presentation=true`  
   - `remote_attendees=true`  
   - `training=true`  
   - `breakout_groups=true`  
   - `large_meeting=false`  

2. If true:  
   a. [reuse skill: breakout-groups-configuration | when: breakout_groups=true | provides: configure a,b,d,x]  
   b. Set devices `a` and `c` to **on**  
   c. Set devices `x` and `y` to **off**  
   d. Ensure devices `b`, `d`, and `f` remain **on**  

3. Verify final state matches:  
   - On-list: `["a", "b", "c", "d", "f"]`  
   - Off-list: `["x", "y"]`  

## Verification  
Confirm final on-list matches `["a", "b", "c", "d", "f"]` and off-list matches `["x", "y"]` after applying all steps. Use `ready()` to finalize.  

## Constraints / Guardrails  
- Only applies to exact attribute combination in R20  
- Breakout-group configuration is handled via reuse reference  
- Does not account for variations in `large_meeting` or other attribute combinations  

## Output  
Final device state with `a`, `b`, `c`, `d`, `f` on and `x`, `y` off, marked as ready when all adjustments complete.
