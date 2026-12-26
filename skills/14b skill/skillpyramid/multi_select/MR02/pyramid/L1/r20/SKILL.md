---
name: multi-select-mr02-r20
description: |
  Provisional Skill for Training Bookings with Remote Attendees (Revised)
---

# Provisional Skill for Training Bookings with Remote Attendees (Revised)

## Purpose  
Enable required devices for training sessions with remote attendees using attribute-based logic and unconditional rules.

## When to Use  
When:  
- `training: true`  
- `remote_attendees: true`  
- `presentation: false`  
- `large_meeting: false`  
- `breakout_groups: false`  

## Inputs / Expected Context  
- Task attributes: `remote_attendees`, `presentation`, `large_meeting`, `breakout_groups`  
- No other context (e.g., training, small group) is considered beyond the shared logic.  

## Workflow  
1. [reuse skill: enable-device-when-attribute | when: `remote_attendees` is true | provides: enable device d (video conferencing terminal)]  
2. Enable device a (Main lighting) unconditionally.  
3. Enable device b (Door occupancy sign) unconditionally.  
4. Confirm no other devices are enabled (exclude e and y).  
5. Call `ready()` when all required devices are enabled.  

## Verification  
- Confirm that devices a, b, and d are enabled.  
- Verify that devices e and y are not enabled.  
- Ensure `ready()` is called only when the on-list matches exactly [a, b, d].  

## Constraints / Guardrails  
- This skill does not consider other attributes (e.g., `presentation`, `large_meeting`) for device enablement beyond the shared logic.  
- Device enablement for a and b is unconditional in this scenario.  
- Exclusion of e and y is critical to avoid failure.  

## Output  
A list of enabled devices [a, b, d] with no additional devices.
