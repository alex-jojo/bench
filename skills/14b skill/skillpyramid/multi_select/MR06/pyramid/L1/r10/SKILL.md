---
name: multi-select-mr06-r10
description: |
  Provisional Skill for Instance R10 with atomic device enablement
---

# Provisional Skill for Instance R10

## Purpose  
Delegate device enablement logic to a shared atomic capability while retaining task-specific validation rules for this instance.

## When to Use  
Triggered when:  
- `training=true` (requires lectern amplification)  
- `presentation=true` (requires projector)  
- `large_meeting=true` (requires main lighting + door occupancy sign)  
- `breakout_groups=false` (excludes shared whiteboard link)  

## Inputs / Expected Context  
- Booking attributes (`training`, `presentation`, `large_meeting`, `breakout_groups`)  
- Current device state (all devices start off)  

## Workflow  
1. [reuse skill: device-enablement-attributes | when: attribute conditions met | provides: device enablement based on attributes]  
2. Verify shared whiteboard link (f) is **not** enabled when `breakout_groups` is false (task failure occurs if included)  
3. Confirm on-list matches required devices: a, b, c, e (but not f)  

## Verification  
- Ensure devices a, b, c, e are enabled via the atomic skill  
- Confirm device f is explicitly excluded when breakout_groups is false  
- Validate task failure occurs if f is included in the on-list  

## Constraints / Guardrails  
- Relies on device-enablement-attributes for core device logic  
- Must explicitly validate exclusion of f when breakout_groups is false  
- Does not handle untested scenarios (e.g., a for small meetings)  

## Output  
A complete on-list of enabled device IDs (a, b, c, e) with explicit exclusion of f, ready for final confirmation.
