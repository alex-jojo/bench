---
name: multi-select-mr03-r11
description: |
  Provisional Skill for Room Setup
---

### Provisional Skill for Room Setup

**Observed Conditions (R11):**  
- **Booking Attributes:** `remote_attendees = true`, `training = true`, `presentation = false`, `large_meeting = false`, `breakout_groups = false`.  
- **Final On-List:** `["a", "b", "c", "d"]` (after turning off `f` and `y`).  
- **Task Success:** `false` (setup incomplete or incorrect).  

**Supported Rules:**  
1. **Remote attendees + training** may require devices `a`, `b`, `c`, and `d` to be **on**.  
   - Evidence: These devices were enabled during the attempt, earning rewards for toggling them to `on`.  
2. **Devices `f` and `y`** should be **off** under these conditions.  
   - Evidence: Turning them off earned rewards, suggesting they were initially in the wrong state.  

**Unresolved Alternatives:**  
- The failure (`task_success = false`) implies at least one device was incorrectly set. Possible candidates:  
  - **Untested:** Devices `e`, `g`, or others not mentioned in the trajectory might be required (e.g., for training or remote setup).  
  - **Excluded:** Devices `f` and `y` are likely **not required** when `remote_attendees` and `training` are true.  

**Applicability:**  
This rule applies to bookings with `remote_attendees = true` and `training = true`. However, a single episode cannot confirm whether other attributes (e.g., `presentation`, `large_meeting`) modify this setup.  

**Caveat:**  
The evidence does not rule out the need for additional devices or confirm the correctness of `a`, `b`, `c`, and `d` in all scenarios. Further data is needed to validate this provisional skill.
