---
name: multi-select-mr08-r02
description: |
  Provisional Skill for Instance R02
---

### Provisional Skill for Instance R02

**Supported Rules:**
- **Enable `b` (Door occupancy sign)** when `large_meeting` is true.  
  *Evidence:* Enabled in step 2 (reward 1), and likely required for large groups to indicate room occupancy.  
- **Enable `c` (Projector)** when `presentation` is true.  
  *Evidence:* Enabled in step 3 (reward 1), consistent with presentation needs.  
- **Enable `a` (Main lighting)** always.  
  *Evidence:* Enabled in step 4 (reward 1), likely a baseline requirement.  
- **Enable `f` (Shared whiteboard link)** when `breakout_groups` is true.  
  *Evidence:* Enabled in step 5 (reward 1), aligns with breakout group collaboration.  
- **Enable `e` (Lectern amplification)** when `presentation` is true.  
  *Evidence:* Enabled in step 6 (reward 1), supports audio for presentations.  

**Excluded Devices:**
- **Do not enable `d` (Video conferencing terminal)** when `remote_attendees` is false.  
  *Evidence:* Enabled in step 1 (reward 0) and included in the final list, but task failed. This suggests `d` is unnecessary for in-person meetings.  

**Unresolved Alternatives:**
- The role of `x` (Background music) or `y` (Decorative lights) is not tested here.  
- Whether `a` (Main lighting) is required for all meetings (not just large ones) remains untested.  

**Applicability:**  
This rule applies when `large_meeting=true`, `remote_attendees=false`, `training=false`, `presentation=true`, and `breakout_groups=true`.  

**Citations:**  
- Trajectory R02: Enabled `a`, `b`, `c`, `e`, `f` (rewarded), but included `d` (unrewarded). Final list failed due to `d`.  
- Reward pattern: Only `d` (step 1) earned 0, confirming it is not required here.  

**Note:** A single episode cannot establish universal rules (e.g., "always enable `a`"), but this trajectory supports the above conditions. Alternative explanations (e.g., `d` required for lighting) are not ruled out by the evidence.
