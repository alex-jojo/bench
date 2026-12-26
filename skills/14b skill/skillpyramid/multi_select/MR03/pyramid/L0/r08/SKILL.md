---
name: multi-select-mr03-r08
description: |
  Provisional Skill for Instance R08
---

### Provisional Skill for Instance R08

**Supported Rules:**  
- **Projector (c)** is required when `presentation` is true (observed in R08).  
- **Video conferencing terminal (d)** is required when `remote_attendees` is true (observed in R08).  
- **Shared whiteboard link (f)** is required when `presentation` is true (observed in R08).  
- **Main lighting (a)** is required when `large_meeting` is true (observed in R08).  

**Excluded Possibilities:**  
- **Door occupancy sign (b)** and **lectern amplification (e)** are not required in this scenario. The trajectory enabled both, but the final outcome (`task_success: false`) indicates they were unnecessary.  

**Unresolved Alternatives:**  
- The policy may require **main lighting (a)** for `large_meeting`, but the evidence does not confirm whether `main lighting` is universally required for all large meetings or only in specific contexts.  
- The role of **shared whiteboard link (f)** in `presentation` scenarios is supported here, but further evidence is needed to confirm it is always required.  

**Applicability:**  
This rule applies to scenarios where `large_meeting`, `remote_attendees`, and `presentation` are all true, and `training` and `breakout_groups` are false.  

**Citations:**  
- Trajectory R08: Enabled devices `a`, `b`, `c`, `d`, `e`, `f` but failed, indicating `b` and `e` were incorrect.  
- Reward increments for `b`, `c`, `d`, `f` suggest partial alignment with policy, but the final failure confirms over-inclusion.
