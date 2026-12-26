---
name: multi-select-mr11-r13
description: |
  Provisional Skill for Instance R13
---

### Provisional Skill for Instance R13

**Supported Rules:**  
- **Projector (c)** is required when `presentation` is true (observed in steps and confirmed by reward=1 for enabling c).  
- **Shared whiteboard link (f)** is required when `breakout_groups` is true (observed in steps and confirmed by reward=1 for enabling f).  
- **Main lighting (a)** is required for `large_meeting` (reward=1 for enabling a).  
- **Door occupancy sign (b)** is required for `large_meeting` (reward=1 for enabling b).  

**Excluded Devices:**  
- **Lectern amplification (e)** is **not required** (reward=0 for enabling e, suggesting it was unnecessary).  
- **Decorative lights (y)** are **not required** (reward=0 for enabling y, indicating they were extra).  

**Unresolved Alternatives:**  
- The policy does not explicitly link `large_meeting` to `door occupancy sign (b)` or `main lighting (a)`, so these inferences are provisional.  
- No evidence confirms whether `breakout_groups` necessitates `shared whiteboard link (f)` beyond this case.  

**Observations from R13:**  
- Enabling `e` and `y` resulted in a failed task, confirming they were not part of the correct set.  
- The correct on-list should be `["a", "b", "c", "f"]` (based on rewards and task failure).  

**Conclusion:**  
For `large_meeting=true`, `presentation=true`, and `breakout_groups=true`, enable **c, f, a, and b**. Avoid `e` and `y`. This rule applies to this instance but requires further testing for generalization.
