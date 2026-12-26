---
name: multi-select-mr11-r15
description: |
  Provisional Skill for Instance R15
---

### Provisional Skill for Instance R15

**Supported Rules:**  
- **Enable "Main lighting" (a)** when `training` is true (reward +1 for enabling a).  
- **Enable "Door occupancy sign" (b)** when `large_meeting` is true (reward +1 for enabling b).  
- **Enable "Projector" (c)** when `presentation` is true (reward +1 for enabling c).  
- **Enable "Video conferencing terminal" (d)** when `remote_attendees` is true (reward +1 for enabling d).  

**Excluded Devices:**  
- **"Shared whiteboard link" (f)** was enabled but earned 0 reward, indicating it is not required for this configuration.  
- **"Lectern amplification" (e)** was enabled but the task failed, suggesting it is not required when `breakout_groups` is false and `presentation` is true (no explicit reward for e).  

**Unresolved Alternatives:**  
- The policy may require `a`, `b`, `c`, and `d` for this combination of attributes (`training`, `large_meeting`, `remote_attendees`, `presentation`). However, the failure to confirm readiness after enabling these (plus e and f) implies the correct set might exclude `e` and `f`.  

**Evidence:**  
- Trajectory R15: Rewards for `a`, `b`, `c`, and `d` confirm their inclusion.  
- Task failure after enabling `e` and `f` suggests these are not required here.  
- No evidence supports `e` or `f` as mandatory for `training` + `presentation` + `remote_attendees`.  

**Applicability:**  
This rule applies to bookings with `training=true`, `large_meeting=true`, `remote_attendees=true`, `presentation=true`, and `breakout_groups=false`. Alternative configurations (e.g., `breakout_groups=true`) may require additional devices not tested here.
