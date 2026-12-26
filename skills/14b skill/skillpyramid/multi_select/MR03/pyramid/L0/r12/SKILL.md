---
name: multi-select-mr03-r12
description: |
  Provisional Skill for Instance R12
---

### Provisional Skill for Instance R12

**Supported Rules**  
- **Enable `d` (Video conferencing terminal)** when `remote_attendees` is true.  
- **Enable `c` (Projector)** when `presentation` is true.  
- **Enable `f` (Shared whiteboard link)** when `breakout_groups` is true.  
- **Enable `a` (Main lighting)** when `training` is true.  
- **Enable `b` (Door occupancy sign)** when `large_meeting` is false (small group).  

**Observations**  
- In this episode, the required devices were `d`, `c`, `f`, `a`, and `b` (rewarded steps).  
- Enabling `e` (Lectern amplification) and `x` (Background music) earned 0 points, indicating they were not required.  
- The task failed due to extra devices (`e`, `x`) being enabled, confirming that these are **not** required under these conditions.  

**Unresolved Alternatives**  
- The policy does not clarify whether `a` (Main lighting) is required for all training sessions or only when combined with `presentation`.  
- The inclusion of `b` (Door occupancy sign) for small groups is supported by this episode but may not be universally required (e.g., if the room’s default state already indicates occupancy).  

**Citations**  
- Trajectory R12: `d`, `c`, `f`, `a`, `b` were rewarded; `e`, `x` were not.  
- Outcome: Task failure due to extra devices (`e`, `x`) despite correct inclusion of `d`, `c`, `f`, `a`, `b`.  

**Applicability**  
This rule applies when `presentation`, `remote_attendees`, `training`, and `breakout_groups` are true, and `large_meeting` is false. Alternative explanations (e.g., `a` or `b` being optional) remain unresolved.
