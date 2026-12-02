---
name: multi-select-mr01-r04
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory establishes that for a booking with `training: true`, `large_meeting: true`, and `breakout_groups: true`, devices **a** and **b** must be **on**, while **f** and **y** must be **off**. The initial state included `e`, `f`, and `y` as on, but `f` and `y` were turned off during setup, and `a` and `b` were turned on. The final on-list `["a", "b", "e"]` matches the target state, confirming that `e` remains on.  

**Supported Rules:**  
- **Always on:** Device `e` is not explicitly tied to any attribute but was initially on and remained on, suggesting it is always required.  
- **Required by training/large_meeting:** Devices `a` and `b` are turned on, aligning with training and large meeting needs.  
- **Turned off due to breakout_groups:** Devices `f` and `y` are turned off, possibly because breakout groups require fewer devices.  

**Unresolved Alternatives:**  
- **Device `e`:** While it remains on, its necessity is not explicitly tied to any attribute, leaving it as an unresolved alternative.  
- **Device `f`/`y`:** Their initial on-state could be due to a different policy (e.g., default setup), but their turning off aligns with breakout groups.  

**Evidence Cited:**  
- Trajectory ID: `R04`  
- Final on-list: `["a", "b", "e"]` (matches target after steps).  
- Steps: `a` and `b` turned on; `f` and `y` turned off.
