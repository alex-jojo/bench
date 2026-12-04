---
name: multi-select-mr09-r11
description: |
  Configure breakout groups and disable non-breakout devices
---

# Breakout Group Setup with Reuse  

## Purpose  
Set devices for breakout groups using a shared configuration and disable unrelated devices (f, y) when breakout_groups is true.  

## When to Use  
Triggered when `breakout_groups` is true **and** `large_meeting` is true in the booking attributes.  

## Inputs / Expected Context  
- Current device states (on-list)  
- Booking attributes: `breakout_groups` (must be true), `large_meeting` (must be true)  

## Workflow  
1. [reuse skill: breakout-groups-configuration | when: breakout_groups=true | provides: configure devices a, b, d, x based on breakout_groups attribute]  
2. Set devices **f** and **y** to **off** (explicitly required for task success in this context).  
3. Verify all configured devices match target states.  

## Verification  
Confirm:  
- Devices **a** and **b** are **on** (via reuse skill).  
- Devices **d** and **x** are **off** (via reuse skill).  
- Devices **f** and **y** are **off** (local rule).  
Call `ready()` when all conditions are met.  

## Constraints / Guardrails  
- Only applies when both `breakout_groups` and `large_meeting` are true.  
- Devices **f** and **y** must be explicitly turned off in this context (not handled by the reused skill).  
- Does not address interactions with `training`, `remote_attendees`, or other attributes.  

## Output  
Room state with breakout group devices (a, b on; d, x off) and f, y off, marked as ready.
