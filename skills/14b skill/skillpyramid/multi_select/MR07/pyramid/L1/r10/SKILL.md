---
name: multi-select-mr07-r10
description: |
  Provisional Skill for Instance R10 with lighting reuse
---

### Provisional Skill for Instance R10 with lighting reuse

**Supported Rules:**  
- **Enable `d` (Video conferencing terminal)** when `remote_attendees` is true.  
- **Enable `e` (Lectern amplification)** when `training` is true.  
- **Enable `b` (Door occupancy sign)** and **[reuse skill: enable-main-lighting-on-room-ready | when: room readiness confirmation | provides: main lighting activation]** for all training sessions (regardless of other attributes).  

**Observations:**  
- In this episode, enabling `d`, `e`, `b`, and `a` earned rewards (1 point each), while enabling `c` (Projector) and `f` (Shared whiteboard link) earned 0. This suggests `c` and `f` are not required for the given conditions (`training=true`, `remote_attendees=true`, `presentation=false`, `large_meeting=false`, `breakout_groups=false`).  
- The final on-list included `c` and `f`, which were not rewarded, and the task failed, confirming they were unnecessary.  

**Unresolved Alternatives:**  
- Whether `b` (Door occupancy sign) is tied to `training=true` or other attributes like `large_meeting`.  

**Excluded Possibilities:**  
- `c` (Projector) is not required when `presentation=false`.  
- `f` (Shared whiteboard link) is not required when `breakout_groups=false`.  

**Citations:**  
- Trajectory R10: Enabling `d`, `e`, `b`, and `a` earned rewards, while `c` and `f` did not.  
- Outcome: Task failed due to inclusion of `c` and `f` in the final on-list.  

**Note:** This skill applies to the specific conditions in R10. Further data is needed to confirm broader rules (e.g., whether `b` is universally required for training sessions).
