---
name: multi-select-mr12-r20
description: |
  Provisional Skill for Room Setup
---

### Provisional Skill for Room Setup

**Supported Rules:**
1. **Enable Video Conferencing Terminal (`d`)** when `remote_attendees` is true.  
   - *Evidence:* Enabled `d` in trajectory `R20` where `remote_attendees` was true, and it contributed to task success.

2. **Enable Main Lighting (`a`), Door Occupancy Sign (`b`), and Lectern Amplification (`e`)** when `large_meeting` is true.  
   - *Evidence:* These devices were enabled in trajectory `R20` where `large_meeting` was true, and the task succeeded. No conflicting observations rule out this pattern.

**Unresolved Alternatives:**
- The policy may require additional devices (e.g., `f` for shared whiteboards) in other contexts, but this instance does not test them.  
- The role of `e` (lectern amplification) might depend on other attributes (e.g., `presentation` or `training`), but this case had `presentation = false` and `training = false`.  

**Excluded Possibilities:**
- Devices not used in this case (`c`, `f`, `x`, `y`) are not required here, but their necessity in other scenarios remains untested.  

**Applicability:**  
This skill applies to scenarios with `large_meeting = true` and/or `remote_attendees = true`. Further data is needed to confirm or refine these rules.
