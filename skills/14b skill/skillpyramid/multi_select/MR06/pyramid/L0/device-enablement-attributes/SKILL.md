---
name: device-enablement-attributes
description: |
  Enable devices based on specific booking attributes
---

# Device Enablement by Booking Attributes  

## Purpose  
Provide a reusable atomic capability to enable devices `d`, `c`, `f`, `a`, `b`, and `e` based on the presence of `remote_attendees`, `presentation`, `breakout_groups`, `large_meeting`, and `training` attributes.  

## When to Use  
Triggered when any of the following attributes are true:  
- `remote_attendees` → enable `d` (Video conferencing terminal)  
- `presentation` → enable `c` (Projector)  
- `breakout_groups` → enable `f` (Shared whiteboard link)  
- `large_meeting` → enable `a` (Main lighting) and `b` (Door occupancy sign)  
- `training` → enable `e` (Lectern amplification)  

## Inputs / Expected Context  
- Booking attributes (`remote_attendees`, `presentation`, `breakout_groups`, `large_meeting`, `training`)  
- Current device state (all devices start off)  

## Workflow  
1. Check if `remote_attendees` is true → enable device `d`.  
2. Check if `presentation` is true → enable device `c`.  
3. Check if `breakout_groups` is true → enable device `f`.  
4. Check if `large_meeting` is true → enable devices `a` and `b`.  
5. Check if `training` is true → enable device `e`.  
6. Confirm no other devices are enabled unless explicitly required by these rules.  

## Verification  
- Ensure devices are enabled **only** when their corresponding attribute is true.  
- Confirm the on-list matches the exact set of enabled devices derived from the attributes.  

## Constraints / Guardrails  
- This skill does not handle device disablement or interactions beyond the listed rules.  
- Each device is enabled **only** when its specific attribute is true (e.g., `d` is never enabled when `remote_attendees` is false).  
- Does not address untested scenarios (e.g., `a` for small meetings, `f` for non-breakout groups).  

## Output  
A complete on-list of enabled device IDs (`d`, `c`, `f`, `a`, `b`, `e`) matching the attributes, ready for final confirmation.
