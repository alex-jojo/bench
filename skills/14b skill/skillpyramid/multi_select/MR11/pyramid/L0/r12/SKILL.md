---
name: multi-select-mr11-r12
description: |
  Provisional Skill for Instance R12
---

### Provisional Skill for Instance R12

**Supported Rules**  
- **Device `a` (Main lighting)** is required when `large_meeting` is true.  
- **Device `b` (Door occupancy sign)** is required when `large_meeting` is true.  
- **Device `f` (Shared whiteboard link)** is required when `training` is true and `breakout_groups` is true.  

**Applicability**  
These rules apply to the conditions in this episode:  
- `large_meeting` = true (organizer described the group as large).  
- `training` = true (explicitly stated).  
- `breakout_groups` = true (explicitly stated).  
- `remote_attendees` = false (everyone attends in person).  
- `presentation` = false (no presentation planned).  

**Observations**  
- Enabling `a`, `b`, and `f` led to a successful task completion (`task_success`: true).  
- No reward was given for enabling `c` (Projector) or `d` (Video conferencing terminal), which are irrelevant here due to `remote_attendees` = false.  

**Unresolved Alternatives**  
- The policy may require `a` (Main lighting) for all meetings, but this cannot be confirmed from a single example.  
- The role of `f` (Shared whiteboard link) might also depend on `presentation` or other attributes not tested here.  

**Excluded Possibilities**  
- Devices unrelated to `large_meeting`, `training`, or `breakout_groups` (e.g., `x` or `y`) are not required in this context.  

**Cited Trajectory**  
- Episode `R12` confirmed the inclusion of `a`, `b`, and `f` under the given conditions.
