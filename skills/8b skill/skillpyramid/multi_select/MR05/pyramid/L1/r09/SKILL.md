---
name: multi-select-mr05-r09
description: |
  Device Requirements for Remote-Enabled Presentations in Small Groups
---

**Skill: Device Requirements for Remote-Enabled Presentations in Small Groups**

## Purpose  
Provides device configuration for remote-enabled presentations in small group settings, building on foundational base devices.

## When to Use  
When `remote_attendees` is true, `presentation` is true, `large_meeting` is false, and `breakout_groups` is false.

## Inputs / Expected Context  
- `remote_attendees` = true  
- `presentation` = true  
- `large_meeting` = false  
- `breakout_groups` = false  

## Workflow  
1. [reuse skill: base-devices-setup | when: any meeting | provides: main lighting (a) and door occupancy sign (b)]  
2. Enable **Video Conferencing Terminal (d)** to support remote attendees.  
3. Enable **Projector (c)** for presentation needs.  

## Verification  
Confirm **Video Conferencing Terminal (d)** and **Projector (c)** are enabled, and the base devices setup skill’s requirements are satisfied.  

## Constraints / Guardrails  
- **Main lighting (a)** and **Door Occupancy Sign (b)** are always required and cannot be excluded.  
- **Video Conferencing Terminal (d)** and **Projector (c)** are conditionally required based on `remote_attendees` and `presentation`.
