---
name: multi-select-mr09-r11
description: |
  Skill: Device Requirements for Large Meetings with Remote Attendees and Presentations using foundational devices
---

### Skill: Device Requirements for Large Meetings with Remote Attendees and Presentations

**Purpose**  
Ensure foundational lighting and occupancy devices are enabled via reuse, then add presentation and remote conferencing equipment as needed.

**When to Use**  
- When `large_meeting = true`, `remote_attendees = true`, and `presentation = true`  
- As a specialized configuration of the large-meeting-foundational-devices skill  

**Inputs / Expected Context**  
- `large_meeting = true`  
- `remote_attendees = true`  
- `presentation = true`  
- `training = false`  
- `breakout_groups = false`  

**Workflow**  
1. [reuse skill: large-meeting-foundational-devices | when: large_meeting = true | provides: a, b]  
2. Enable **Video conferencing terminal (d)** when `remote_attendees = true` (rewarded in step 5, included in the on-list).  
3. Enable **Projector (c)** when `presentation = true` (rewarded in step 2, included in the on-list).  

**Verification**  
- Confirm `a` (Main lighting) and `b` (Door occupancy sign) are enabled via reuse.  
- Validate `c` (Projector) and `d` (Video conferencing terminal) are enabled only when their respective attributes are true.  
- Ensure no unnecessary devices (e.g., `e`, `y`) are included, as they were not rewarded in historical records.  

**Constraints / Guardrails**  
- Relies on large-meeting-foundational-devices for foundational devices.  
- Only adds `c` and `d` when their attributes are explicitly true.  
- Does not enable `e` (Lectern amplification) or `y` (Decorative lights) under any conditions.  

**Output**  
- `a` (Main lighting) and `b` (Door occupancy sign) enabled via reuse.  
- `c` (Projector) and `d` (Video conferencing terminal) enabled conditionally based on `presentation` and `remote_attendees`.
