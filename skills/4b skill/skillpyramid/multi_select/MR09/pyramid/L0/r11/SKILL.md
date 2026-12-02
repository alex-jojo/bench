---
name: multi-select-mr09-r11
description: |
  Skill Output
---

### Skill Output

**Provisional Skill:**  
For a booking with `breakout_groups` true, devices `f` and `y` must be **on**. This is supported by the trajectory where turning them off (steps 2 and 3) resulted in a failed task (`task_success`: false), indicating the final on-list `["a", "b", "c"]` did not meet the required state. The initial on-list included `f` and `y`, but their exclusion led to failure, ruling out their necessity as off.  

**Supported Rules:**  
- **`breakout_groups` true → `f` and `y` must be on**: The trajectory’s failure after turning `f` and `y` off confirms this rule.  
- **`large_meeting` true → devices `a`, `b`, `c` are on**: The final on-list `["a", "b", "c"]` aligns with this, as `large_meeting` is true.  

**Unresolved Alternatives:**  
- **`f` and `y` might be off** in some contexts: The evidence rules this out for this booking, but no other trajectory explicitly tests this scenario.  
- **`breakout_groups` might require additional devices**: The trajectory only tested `f` and `y`, leaving open the possibility of other devices being required.  

**Citations:**  
- Trajectory ID: `R11`  
- Observation: Final on-list `["a", "b", "c"]` after turning `f` and `y` off led to `task_success`: false.  
- Policy: Devices are required based on attributes; `breakout_groups` and `large_meeting` directly influence device states.
