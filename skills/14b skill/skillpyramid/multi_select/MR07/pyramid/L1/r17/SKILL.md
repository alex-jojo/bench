---
name: multi-select-mr07-r17
description: |
  Provisional Skill for Instance R17 with lighting delegation
---

### Provisional Skill for Instance R17

**Supported Rules:**  
- **`d` (Video conferencing terminal)** is required when `remote_attendees` is true.  
- **`f` (Shared whiteboard link)** is required when `breakout_groups` is true.  
- **`b` (Door occupancy sign)** is required when `large_meeting` is true.  
- **`e` (Lectern amplification)** is required when both `large_meeting` and `breakout_groups` are true.  

**Applicability:**  
This configuration was confirmed successful for the conditions:  
- `large_meeting = true`  
- `remote_attendees = true`  
- `breakout_groups = true`  
- `presentation = false`  
- `training = false`  

**Unresolved Alternatives:**  
- The inclusion of `e` (Lectern amplification) is not definitively tied to a single attribute. It may be required for `breakout_groups` (group discussions) or `large_meeting` (audibility).  
- Devices like `c` (Projector) or `x` (Background music) were not enabled here, but their exclusion does not rule out potential use in other scenarios.  

**Citations:**  
- Enabled devices: `a`, `b`, `d`, `e`, `f` (Trajectory R17, steps 1–6).  
- Task success confirmed with this exact set (Outcome: `task_success = true`).  

**Reused Capabilities:**  
[reuse skill: enable-main-lighting-on-room-ready | when: room readiness confirmation | provides: main lighting activation]

**Note:** A single episode cannot establish universal rules. These observations apply to this specific configuration and may not generalize to other attribute combinations.

## Workflow Adjustments
1. [reuse skill: enable-main-lighting-on-room-ready | when: room readiness confirmation | provides: main lighting activation]
2. Enable device "b" (Door occupancy sign) when `large_meeting` is true
3. Enable device "d" (Video conferencing terminal) when `remote_attendees` is true
4. Enable device "f" (Shared whiteboard link) when `breakout_groups` is true
5. Enable device "e" (Lectern amplification) when both `large_meeting` and `breakout_groups` are true
6. Confirm the on-list contains exactly the required devices before calling ready()

## Verification Adjustments
- The on-list must contain "a" (Main lighting) as enabled through the reused skill
- The device status shows "a" as enabled via the delegated capability
- All other device requirements remain verified as per original workflow
