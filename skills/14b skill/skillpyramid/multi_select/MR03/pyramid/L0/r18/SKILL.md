---
name: multi-select-mr03-r18
description: |
  Provisional Skill for Instance R18
---

### Provisional Skill for Instance R18

**Supported Rules (Evidence-Based):**  
- **Enable `a` (Main lighting)** when `large_meeting` is true.  
  *Observation:* Enabled `a` earned a reward (step 4), suggesting it is required for large groups.  
- **Enable `b` (Door occupancy sign)** when `large_meeting` is true.  
  *Observation:* Enabled `b` earned a reward (step 3), indicating it is required for large groups.  
- **Enable `e` (Lectern amplification)** when `breakout_groups` is true.  
  *Observation:* Enabled `e` earned a reward (step 6), implying it is needed for breakout groups.  
- **Enable `f` (Shared whiteboard link)** when `breakout_groups` is true.  
  *Observation:* Enabled `f` earned a reward (step 7), suggesting it is required for breakout groups.  

**Excluded Possibilities (Evidence Rules Out):**  
- **`c` (Projector)** is not required when `presentation` is false.  
  *Observation:* Enabled `c` did not earn a reward (step 1), and the task failed with it included, indicating it is unnecessary here.  
- **`d` (Video conferencing terminal)** is not required when `remote_attendees` is false.  
  *Observation:* Enabled `d` did not earn a reward (step 5), and its inclusion likely caused the failure.  
- **`y` (Decorative lights)** is not required in this context.  
  *Observation:* Enabled `y` did not earn a reward (step 2), and its inclusion was unnecessary.  

**Unresolved Alternatives:**  
- The role of `e` (Lectern amplification) in non-presentation scenarios is unclear. While it earned a reward here, its necessity for `breakout_groups` alone is not definitively proven.  
- The interaction between `f` (Shared whiteboard link) and `breakout_groups` is supported by this case but may depend on other attributes (e.g., `training`).  

**Applicability:**  
This rule applies when `large_meeting` is true and `breakout_groups` is true, regardless of `presentation`, `remote_attendees`, or `training`.  

**Citations:**  
- Rewards for `a`, `b`, `e`, and `f` (steps 3–7).  
- Task failure with `c`, `d`, and `y` included (outcome).
