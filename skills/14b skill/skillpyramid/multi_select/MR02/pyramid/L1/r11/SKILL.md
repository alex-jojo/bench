---
name: multi-select-mr02-r11
description: |
  Provisional Skill for Instance R11 with Reused Device Logic
---

# Provisional Skill for Instance R11 with Reused Device Logic

## Purpose  
Enable devices for large in-person meetings with presentations while reusing shared device-attribute logic.

## When to Use  
For large in-person meetings (`large_meeting = true`, `remote_attendees = false`) with presentations (`presentation = true`).

## Inputs / Expected Context  
- Task attributes: `large_meeting = true`, `remote_attendees = false`, `presentation = true`, `training = false`, `breakout_groups = false`  
- No requirement for breakout groups or remote attendees

## Workflow  
1. [reuse skill: enable-device-when-attribute | when: attribute conditions met | provides: device enablement based on `remote_attendees`, `presentation`, `large_meeting`, `breakout_groups`]
2. Confirm devices c (projector) and b (door occupancy sign) are enabled via reused logic.
3. Check if `large_meeting = true` and `presentation = true` → enable device a (main lighting).
4. Check if `large_meeting = true` and `presentation = true` → enable device e (lectern amplification).

## Verification  
- Devices c and b must be enabled via reuse reference (no direct enable calls)  
- Devices a and e must be enabled when `large_meeting` and `presentation` are both true  
- Final on-list must contain exactly a, b, c, e (no extra devices)  
- Device d (video conferencing terminal) must remain disabled due to `remote_attendees = false`  

## Constraints / Guardrails  
- Cannot enable device d (video conferencing terminal) directly due to `remote_attendees = false`  
- Cannot enable device f (shared whiteboard link) as `breakout_groups = false`  
- Must not enable decorative lights (y) or other non-core devices

## Output  
Enabled devices: a (main lighting), b (door occupancy sign), c (projector), e (lectern amplification)
