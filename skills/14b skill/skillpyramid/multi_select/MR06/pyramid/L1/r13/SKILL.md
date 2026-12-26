---
name: multi-select-mr06-r13
description: |
  Provisional Skill for Instance R13 with shared device enablement logic
---

# Provisional Skill for Instance R13 with Shared Device Enablement

## Purpose  
Delegate device enablement to the shared atomic skill while retaining task-specific rules for door occupancy sign (b) when remote_attendees is false.

## When to Use  
Triggered when handling a session with:  
- `presentation` true (requires projector)  
- `training` true (requires lectern amplification)  
- `remote_attendees` false (requires door occupancy sign)  
- `large_meeting` false (avoids main lighting/door sign)  

## Inputs / Expected Context  
- Booking attributes: `presentation`, `training`, `remote_attendees`  
- Device state: All devices start off  
- Reuse reference to `device-enablement-attributes` for core device rules  

## Workflow  
1. [reuse skill: device-enablement-attributes | when: any booking attributes | provides: core device enablement]  
2. If `remote_attendees` is false, enable device `b` (Door occupancy sign) explicitly.  
3. Confirm no other devices are enabled unless explicitly required by these rules.  

## Verification  
- Ensure `device-enablement-attributes` handles `d`, `c`, `f`, `a`, `e` based on attributes.  
- Confirm `b` is enabled only when `remote_attendees` is false (not covered by shared rules).  
- Validate on-list matches task-specific requirements for R13.  

## Constraints / Guardrails  
- Does not override shared rules for `a`/`b` (avoids conflicts with `large_meeting` logic).  
- Only adds `b` enablement when `remote_attendees` is false (not covered by shared part).  
- Assumes `large_meeting` is false (as per original R13 context).  

## Output  
A complete on-list containing:  
- Devices enabled via `device-enablement-attributes` (based on attributes)  
- Device `b` explicitly enabled when `remote_attendees` is false
