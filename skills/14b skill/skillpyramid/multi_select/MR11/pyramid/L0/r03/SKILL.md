---
name: multi-select-mr11-r03
description: |
  Provisional Skill for Instance R03
---

### Provisional Skill for Instance R03

**Supported Rules:**
- **Enable `c` (Projector)** when `presentation` is true.  
  *Evidence:* Enabled in step 3 (reward 1).  
- **Enable `d` (Video conferencing terminal)** when `remote_attendees` is true.  
  *Evidence:* Enabled in step 4 (reward 1).  
- **Enable `f` (Shared whiteboard link)** when `breakout_groups` is true.  
  *Evidence:* Enabled in step 1 (reward 1).  

**Excluded Device:**  
- **Do not enable `a` (Main lighting)** in this scenario.  
  *Evidence:* Enabled in step 2 (reward 1), but the final `ready()` call failed, indicating `a` was unnecessary.  

**Unresolved Alternatives:**  
- Whether `x` (Background music) or `y` (Decorative lights) are required for `large_meeting` is untested.  
- Whether `b` (Door occupancy sign) is needed for `large_meeting` remains unconfirmed.  

**Applicability:**  
This rule applies to cases with `large_meeting`, `remote_attendees`, `presentation`, and `breakout_groups` true.  

**Citations:**  
- Step 2: `enable_device("a")` rewarded (1 point) but led to failure.  
- Outcome: `task_success: false` with on-list `["a", "c", "d", "f"]`.
