---
name: multi-select-mr02-r11
description: |
  Skill: Device Configuration for Breakout Groups and Training
---

### Skill: Device Configuration for Breakout Groups and Training  
**Rules:**  
- **When `breakout_groups` is true**, devices `f` and `y` must remain **on**. Turning them off (as in step 4 and 5) directly caused the task failure (trajectory R11).  
- **When `training` is true**, device `e` must be **on** (confirmed by step 3).  
- **When `presentation` is true**, device `a` must remain **on** (initial state and final on-list).  
- **Device `c`** was initially on but turned off (step 2). This action is **untested**—it may or may not be required by other attributes (e.g., `large_meeting`).  

**Evidence:**  
- Trajectory R11’s failure occurred after turning off `f` and `y`, which were part of the initial on-list. The policy likely requires these devices for breakout groups.  
- Device `e` was correctly turned on (step 3), aligning with the training attribute.  
- Device `a` remained on throughout, consistent with the presentation attribute.  

**Unresolved Alternatives:**  
- Whether `c` is required by `large_meeting` (e.g., for additional seating or audio systems) remains untested. The policy could require it, but the trajectory does not confirm this.  
- Device `b` was turned on (step 1) but its necessity is unclear. It may be linked to other attributes (e.g., remote attendees, though `remote_attendees` was false in this case).  

**Applicability:**  
This skill applies to bookings with `breakout_groups` and `training` set to true. It explicitly rules out turning off `f` and `y` under these conditions. Other devices (e.g., `c`, `b`) require further analysis.
