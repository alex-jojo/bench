---
name: multi-select-mr01-r01
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The room setup for a booking with `breakout_groups: true` requires devices **a** and **b** to be **on**, while devices **d** and **x** must be **off**. This is supported by the trajectory where turning on **a** (initially off) and turning off **d** and **x** (initially on) aligns with the final on-list `["a", "b"]` and confirms the room as ready.  

**Rules Established:**  
- **Always On:** Devices **a** and **b** are required when `breakout_groups: true`.  
- **Always Off:** Devices **d** and **x** are excluded when `breakout_groups: true`.  

**Unresolved Alternatives:**  
- The policy could theoretically require **c** to be on/off based on untested attributes (e.g., `training` or `large_meeting`), but the booking attributes (`training: false`, `large_meeting: false`) do not trigger such rules.  
- The initial on-list includes **d** and **x**, but their exclusion in the final state is validated by the trajectory, ruling out their necessity for the current booking.  

**Evidence Cited:**  
- Trajectory ID `R01` confirms that turning **a** on (rewarded) and **d/x** off (rewarded) achieves the target state.  
- The final `ready()` call validates the on-list `["a", "b"]` as correct.  

**Untested Possibility:**  
If `breakout_groups` were `false`, devices **d** and **x** might be required, but this scenario is not explored in the trajectory.
