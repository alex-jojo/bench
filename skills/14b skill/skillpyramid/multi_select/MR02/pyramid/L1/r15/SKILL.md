---
name: multi-select-mr02-r15
description: |
  Provisional Skill for Instance R15 with shared device enablement
---

# Provisional Skill for Instance R15 with Shared Device Enablement

## Purpose  
Enable main lighting (a) for all sessions and delegate device enablement for projector (c), video conferencing terminal (d), and shared whiteboard link (f) to a shared rule when their corresponding attributes are true. Enable door occupancy sign (b) specifically for small in-person groups.

## When to Use  
When handling training sessions with:  
- `presentation` = true  
- `breakout_groups` = true  
- `remote_attendees` = false  
- `large_meeting` = false (small group)  

## Inputs / Expected Context  
- Task attributes: `presentation`, `breakout_groups`, `remote_attendees`, `large_meeting`  
- Context-specific condition: group is small and in-person (overrides shared rule for door occupancy sign)  

## Workflow  
1. [reuse skill: enable-device-when-attribute | when: `presentation`, `breakout_groups`, `remote_attendees` true | provides: enable c/d/f]  
2. Enable device a (Main lighting) for all sessions.  
3. If group is small and in-person (not covered by shared rule), enable device b (Door occupancy sign).  

## Verification  
- Confirm device a is always enabled.  
- Confirm devices c/f are enabled when `presentation`/`breakout_groups` are true.  
- Confirm device b is enabled when group is small and in-person (even if `large_meeting` is false).  

## Constraints / Guardrails  
- Device d is not required when `remote_attendees` is false.  
- Device e is not required in this context.  
- Door occupancy sign (b) is enabled only for small in-person groups (not via shared rule for `large_meeting`).  

## Output  
A list of enabled devices: a (always), c/f (when attributes true), and b (when small in-person group).
