---
name: multi-select-mr05-r08
description: |
  Provisional Skill for Room Setup
---

### Provisional Skill for Room Setup

**Supported Rules:**  
- **Devices `a` and `b` must be turned on** when `remote_attendees` and `training` are both true.  
- **Device `f` must be turned off** when `remote_attendees` is true.  

**Applicability:**  
These rules apply to the current booking attributes:  
- `remote_attendees`: true  
- `training`: true  
- `large_meeting`: true (not directly linked to device state in this case)  
- `breakout_groups`: false  

**Evidence:**  
- Turning on `a` and `b` (initially off) and turning off `f` (initially on) led to a successful task completion (`task_success: true`).  
- The final on-list `["a", "b", "d", "e"]` aligns with the target state derived from the booking attributes.  

**Unresolved Alternatives:**  
- The role of `large_meeting` (true) and `breakout_groups` (false) in device configuration is not confirmed by this trajectory.  
- Other combinations of attributes (e.g., `training` alone) might also affect device states, but this case does not test them.  

**Excluded Possibilities:**  
- The initial state (`["d", "e", "f"]`) was corrected by turning off `f`, ruling out scenarios where `f` is required when `remote_attendees` is true.  

**Citations:**  
- Trajectory `R08`: Steps 1–4, `task_success: true`.  
- Observation: `on` list after corrections matches the successful target state.  

This skill is provisional and requires further testing to confirm generalizability across other booking attributes.
