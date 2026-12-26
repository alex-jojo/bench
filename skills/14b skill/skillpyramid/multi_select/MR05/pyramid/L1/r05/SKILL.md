---
name: multi-select-mr05-r05
description: |
  Provisional Skill for Instance R05 utilizing shared lighting/occupancy logic
---

### Provisional Skill for Instance R05

**Supported Rules:**  
- **Enable device d (Video conferencing terminal)** when `remote_attendees` is true.  
  *Evidence:* Enabled in R05 (reward +1) to support remote participation.  

- **[reuse skill: enable-main-lighting-and-door-occupancy-for-large-meetings | when: large_meeting = true | provides: Main lighting (a) and Door occupancy sign (b)]**  
  *Evidence:* Consistently required in 11 episodes with `large_meeting = true` (rewards +1 each).

**Applicability:**  
- These rules apply to the observed conditions: `large_meeting = true`, `remote_attendees = true`, `training = false`, `presentation = false`, `breakout_groups = false`.  
- No other attributes (e.g., `training`, `presentation`, `breakout_groups`) were triggered in this case.  

**Unresolved Alternatives:**  
- **Untested possibilities:**  
  - Whether `large_meeting` also requires other devices (e.g., `f` Shared whiteboard link).  
  - Whether `remote_attendees` might require additional devices (e.g., `c` Projector, `e` Lectern amplification).  
- **Excluded by evidence:**  
  - Devices not enabled in R05 (e.g., `c`, `e`, `f`, `x`, `y`) are not required under the observed conditions, but this does not rule out their necessity in other scenarios.  

**Caveat:**  
A single episode cannot confirm universal rules. These observations are provisional and require validation against additional data.  

---  
*Trajectory ID: R05; Observations: Enabled d, a, b; Outcome: task_success = true.*
