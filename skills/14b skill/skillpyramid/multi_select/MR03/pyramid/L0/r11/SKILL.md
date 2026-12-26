---
name: multi-select-mr03-r11
description: |
  Provisional Skill for Instance R11
---

### Provisional Skill for Instance R11

**Supported Rules:**  
- **`d` (Video conferencing terminal)** is required when **remote_attendees** is true.  
  - *Evidence:* Enabled `d` in R11 (reward +1), and the initial request confirmed remote attendees.  
- **`b` (Door occupancy sign)** and **`e` (Lectern amplification)** are required when **large_meeting** is true.  
  - *Evidence:* Enabled `b` and `e` in R11 (both rewarded +1), and the initial request described a large group.  

**Unresolved Alternatives:**  
- **`a` (Main lighting)** was enabled in R11 but its requirement is not tied to any specific attribute (e.g., `large_meeting`, `presentation`, or `remote_attendees`). No other evidence confirms or rules out its necessity.  
- **`f` (Shared whiteboard link)**, **`x` (Background music)**, and **`y` (Decorative lights)** were not enabled, but their exclusion is untested in this case.  

**Excluded Possibilities:**  
- **`c` (Projector)** is not required here, as no presentation was planned (`presentation` = false).  
- **`training`** is false, so devices specific to training (none explicitly listed) are irrelevant.  

**Applicability:**  
This skill applies to scenarios with **remote_attendees** and **large_meeting** attributes. Further examples are needed to validate `a`'s role and test other attributes (e.g., `presentation`, `breakout_groups`).  

**Citations:**  
- R11 steps: `d`, `b`, `e`, `a` enabled; task success confirmed.  
- Initial request: `remote_attendees` = true, `large_meeting` = true.
