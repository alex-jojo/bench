---
name: multi-select-mr12-r15
description: |
  Provisional Skill
---

### Provisional Skill

**Supported Rules:**
- **Training sessions require shared whiteboard (f) and door occupancy sign (b).**  
  - Evidence: Enabling `f` (reward 1) and `b` (reward 1) in this training session (training=true) contributed to process points.  
- **Main lighting (a) may be required in training sessions.**  
  - Evidence: Enabling `a` (reward 1) was rewarded, though its necessity is not definitively confirmed due to unresolved alternatives (e.g., lighting might be a baseline requirement for all meetings).  

**Excluded Possibilities:**
- **Projector (c) and lectern amplification (e) are not required in this scenario.**  
  - Evidence: Enabling `c` and `e` earned 0 rewards, and their inclusion in the final on-list caused task failure, indicating they were unnecessary.  

**Unresolved Alternatives:**
- The role of `a` (main lighting) and `b` (door occupancy sign) in training sessions may depend on other attributes (e.g., `large_meeting` or `breakout_groups`), but this trajectory does not clarify their dependency.  
- The policy may require `a` for all meetings or `b` for large groups, but the evidence here is insufficient to distinguish these cases.  

**Cited Trajectory:**  
- **R15** (task_success=false, process_points=3): Rewards for `f`, `b`, and `a` suggest their inclusion, while `c` and `e` were excluded.  

**Applicability:**  
This rule applies when `training=true`. Other attributes (e.g., `breakout_groups`) may influence device requirements but are not resolved here.
