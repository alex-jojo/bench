---
name: multi-select-mr03-r17
description: |
  Provisional Skill for Instance R17
---

### Provisional Skill for Instance R17

**Supported Rules**  
- **Enable `d` (Video conferencing terminal)** when `remote_attendees` is **true** and `training` is **true**.  
  - Evidence: Enabled `d` in R17, rewarded **1** (correct inclusion).  
- **Enable `a` (Main lighting)** when `training` is **true**.  
  - Evidence: Enabled `a` in R17, rewarded **1** (correct inclusion).  

**Excluded Possibilities**  
- **Do not enable `y` (Decorative lights)** in this context.  
  - Evidence: Enabled `y` in R17, rewarded **0** (incorrect inclusion).  
- **Do not enable `f` (Shared whiteboard link)** when `presentation` is **false** and `breakout_groups` is **false**.  
  - Evidence: Enabled `f` in R17, rewarded **0** (incorrect inclusion).  
- **Do not enable `e` (Lectern amplification)** when `presentation` is **false**.  
  - Evidence: Enabled `e` in R17, rewarded **0** (incorrect inclusion).  
- **Do not enable `b` (Door occupancy sign)** when `large_meeting` is **false**.  
  - Evidence: Enabled `b` in R17, rewarded **1** (conflicting: reward suggests inclusion, but task failed, implying excess devices).  

**Unresolved Cases**  
- Whether `a` (Main lighting) is required for all `training` sessions or only when `large_meeting` is **true**.  
- Whether `b` (Door occupancy sign) is conditionally required for small groups (but evidence rules it out here).  

**Observations from R17**  
- Task failed due to **extra devices** (`y`, `f`, `e`, `b`) despite correct inclusion of `d` and `a`.  
- Rewards for `d` and `a` confirm their necessity; rewards for others indicate exclusion.  

**Conclusion**  
For `training` = **true** and `remote_attendees` = **true**, enable **only** `d` and `a`. Avoid enabling `y`, `f`, `e`, or `b` unless other attributes (e.g., `large_meeting`, `presentation`) are explicitly **true**.
