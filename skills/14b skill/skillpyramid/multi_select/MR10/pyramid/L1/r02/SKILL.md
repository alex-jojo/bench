---
name: multi-select-mr10-r02
description: |
  Provisional Skill for Instance R02 with Reused Video Conferencing Logic
---

### Provisional Skill for Instance R02

**Supported Rules:**  
- [reuse skill: enable-video-conferencing-for-remote-attendees | when: remote_attendees = true | provides: device d enabled]  
- **Device `f` (Shared whiteboard link)** is required when `training` is true and `breakout_groups` is true.  
- **Device `a` (Main lighting)** and **device `b` (Door occupancy sign)** are required in this scenario, though their direct linkage to attributes like `training` or `remote_attendees` is not explicitly confirmed by the evidence.  

**Applicability:**  
These rules apply to the specific conditions in this episode:  
- `training` = true  
- `remote_attendees` = true  
- `breakout_groups` = true  
- `large_meeting` = false  
- `presentation` = false  

**Unresolved Alternatives:**  
- The inclusion of `a` (Main lighting) and `b` (Door occupancy sign) may depend on unstated policies or environmental factors not captured by the attributes.  
- Other devices (e.g., `c`, `e`, `x`, `y`) are not required in this case but may be necessary in other scenarios with different attribute combinations.  

**Evidence:**  
- Trajectory R02 successfully enabled `a`, `b`, and `f` under the described conditions, with device `d` enabled via the reused rule.  
- No reward was given for enabling other devices, implying they were unnecessary here.  
- The final `ready()` call confirmed the correct set of devices for this instance.  

**Note:** This skill is provisional and based on a single episode. Further data is needed to generalize rules for attributes like `large_meeting` or `presentation`. The video conferencing logic is now delegated to the shared atomic skill.
