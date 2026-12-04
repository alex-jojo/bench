---
name: multi-select-mr03-r08
description: |
  Provisional Skill for Instance R08
---

### Provisional Skill for Instance R08

**Supported Rules (Evidence-Based):**  
- **Devices `a` and `b` should be turned on** when `remote_attendees` is true and `training` is true.  
- **Device `f` should be turned off** when `large_meeting` is true (regardless of `breakout_groups` status).  

**Applicability:**  
These rules apply to the current booking attributes:  
- `remote_attendees`: true  
- `training`: true  
- `large_meeting`: true  
- `breakout_groups`: false  

**Unresolved Alternatives:**  
- The role of `presentation` (false here) in device configuration is untested.  
- Whether `large_meeting` alone (without `training` or `remote_attendees`) affects device `f` remains untested.  
- Other combinations of attributes (e.g., `breakout_groups` true) may alter device states but are not observed here.  

**Excluded Possibilities:**  
- The initial state of `f` being on (in this case) is overridden when `large_meeting` is true, suggesting `large_meeting` may **require** `f` to be off.  

**Citations:**  
- Trajectory R08: Final on-list `["a", "b", "d", "e"]` confirms `a` and `b` were turned on, `f` was turned off.  
- Reward points for setting `a`, `b`, and `f` indicate these changes were critical to success.  

**Note:** This skill is provisional and does not claim universal rules. Further data is needed to confirm dependencies or exceptions.
