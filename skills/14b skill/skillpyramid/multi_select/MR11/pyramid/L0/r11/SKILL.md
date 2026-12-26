---
name: multi-select-mr11-r11
description: |
  Provisional Skill for Instance R11
---

### Provisional Skill for Instance R11

**Supported Rules:**
- **Main lighting (a)** is required for any meeting (always on).  
- **Door occupancy sign (b)** is required for any meeting (always on).  
- **Shared whiteboard link (f)** is required when `breakout_groups` is true.  

**Observations from Trajectory R11:**
- Enabled devices `a`, `b`, and `f` were rewarded (1 point each), indicating they were required.  
- Enabled `x` (background music) and `c` (projector) were not rewarded, suggesting they were not required here.  
- The final on-list included `a`, `b`, `c`, `f`, `x`, which failed the task due to extraneous devices (`c`, `x`).  

**Unresolved Alternatives:**
- The policy does not clarify whether `f` (shared whiteboard) is required **only** for `breakout_groups` or also for other scenarios.  
- No evidence rules out `b` (door sign) being optional in some cases, though it was rewarded here.  

**Conclusion:**
For `breakout_groups` = true, enable `a`, `b`, and `f`. Exclude `c` and `x` unless other attributes (e.g., `presentation`, `remote_attendees`) demand them.
