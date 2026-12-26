---
name: multi-select-mr07-r09
description: |
  Provisional Skill for Instance R09 with lighting delegation
---

### Provisional Skill for Instance R09

**Supported Rules:**
- **Device `c` (Projector)** is required when **presentation is true** (observed in this case).
- **Device `d` (Video conferencing terminal)** is required when **remote_attendees is true** (observed in this case).
- **Device `b` (Door occupancy sign)** is included but its necessity is not definitively tied to any specific attribute.

**Observations:**
- The successful task included enabling **`b` (Door occupancy sign)**, **`c` (Projector)**, and **`d` (Video conferencing terminal)**.
- These devices were enabled in the context of:  
  - `presentation = true`  
  - `remote_attendees = true`  
  - `training = false`  
  - `large_meeting = false`  
  - `breakout_groups = false`  

**Unresolved Cases:**
- **Device `b` (Door occupancy sign)** might be required for all bookings, but this is untested (no evidence rules it out).
- **Device `a` (Main lighting)** is now managed by the [reuse skill: enable-main-lighting-on-room-ready | when: room readiness | provides: main lighting activation].

**Untested Possibilities:**
- Whether `b` is required independently of the observed conditions (e.g., for all meetings).
- Whether other attributes (e.g., `training`, `large_meeting`) could influence these devices in different scenarios.

**Excluded Possibilities:**
- No evidence supports that **`f` (Shared whiteboard link)**, **`x` (Background music)**, or **`y` (Decorative lights)** are required in this configuration. These were not enabled and the task succeeded, suggesting they are not required here.

**Caveat:**  
A single example cannot establish universal rules. These observations apply **only to the conditions in this case**. Further data is needed to confirm or refute broader patterns.

## Workflow
1. [reuse skill: enable-main-lighting-on-room-ready | when: room readiness | provides: main lighting activation]
2. Enable device "b" (Door occupancy sign) using enable_device("b")
3. Enable device "c" (Projector) if presentation is true
4. Enable device "d" (Video conferencing terminal) if remote_attendees is true
5. Confirm the on-list contains "b", "c", "d" before calling ready()

## Verification
- The on-list must contain "b" (Door occupancy sign), "c" (Projector), and "d" (Video conferencing terminal) before calling ready()
- The device status shows "a" (Main lighting) as enabled via the reused skill
- No reward feedback is required for this atomic action
