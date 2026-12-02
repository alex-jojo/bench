---
name: multi-select-mr02-r19
description: |
  Skill: Device Configuration for Training with Breakout Groups
---

### Skill: Device Configuration for Training with Breakout Groups  
**Rules:**  
- **Device 'a' must be on** when `training` is true.  
- **Device 'b' must be on** when `breakout_groups` is true.  
- **Device 'x' must be on** when `breakout_groups` is true.  
- **Devices not explicitly required (e.g., 'd', 'f', 'y') must be off** unless another attribute mandates their state.  

**Applicability:**  
This skill applies to bookings where `training` is true and `breakout_groups` is true. It ensures the minimum required devices are on (a, b, x) and others are off.  

**Unresolved Alternatives:**  
- **Device 'x'** might require additional conditions (e.g., `large_meeting`), but the policy does not specify this.  
- **Device 'b'** could have alternative dependencies (e.g., `remote_attendees`), but the evidence does not confirm this.  

**Evidence:**  
- **Step 1:** Turning on 'a' (rewarded) aligns with `training` being true.  
- **Steps 2–4:** Turning off 'd', 'f', 'y' (rewarded) suggests they are not required.  
- **Final state:** 'a', 'b', 'x' are on, matching the skill's rules. However, the task failed, indicating **untested possibilities** (e.g., another device might need to be on/off).  

**Excluded Possibility:**  
- The policy does not require 'd', 'f', or 'y' for this booking configuration, as their initial states were incorrect and corrected.  

**Note:** This skill is provisional and cannot establish "always/never" rules for other attributes.
