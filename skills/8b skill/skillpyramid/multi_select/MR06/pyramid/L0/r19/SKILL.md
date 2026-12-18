---
name: multi-select-mr06-r19
description: |
  Provisional Skill: Device Requirements for Large Meetings with Breakout Groups and Presentations
---

### Provisional Skill: Device Requirements for Large Meetings with Breakout Groups and Presentations

**Supported Rules:**  
- **Device 'b' (Door occupancy sign)** is required when `large_meeting` is true (confirmed by trajectory step 1, reward 1).  
- **Device 'c' (Projector)** is required for `presentation` (confirmed by trajectory step 3, reward 1).  
- **Device 'f' (Shared whiteboard link)** is required for `breakout_groups` (confirmed by trajectory step 2, reward 1).  

**Unresolved Alternative:**  
- **Device 'e' (Lectern amplification)** may be required for `presentation` if audio support is needed, but the evidence does not confirm this. The trajectory failed to enable 'e', but this could be due to an untested possibility (e.g., visual-only presentation) or an oversight.  

**Evidence:**  
- The trajectory enabled 'b', 'c', and 'f' (steps 1–3), which aligns with the observed rewards.  
- The final `ready()` call failed, indicating missing or incorrect devices.  
- The policy specifies that devices are required based on attributes, but the exact mapping for 'e' is unresolved.  

**Excluded Possibility:**  
- **Device 'd' (Video conferencing terminal)** is excluded because `remote_attendees` is false.  
- **Device 'x' (Background music)** and **'y' (Decorative lights)** are not required for the given conditions.  

**Untested Possibility:**  
- Whether 'e' is necessary depends on whether the presentation requires audio amplification. The evidence does not clarify this, so it remains unresolved.  

**Applicability:**  
This skill applies to scenarios where `large_meeting`, `breakout_groups`, and `presentation` are true, and `remote_attendees` and `training` are false. The outcome depends on enabling 'b', 'c', 'f', and possibly 'e'.
