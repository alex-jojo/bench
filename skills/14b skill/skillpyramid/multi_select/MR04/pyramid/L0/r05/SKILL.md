---
name: multi-select-mr04-r05
description: |
  Provisional Skill for Instance R05
---

### Provisional Skill for Instance R05

**Supported Rules:**
1. **Training Session Requirements**  
   - **Device e (Lectern amplification)** is required when `training=true`.  
     *Evidence*: Enabled in R05 (training=true) and rewarded.  
   - **Device a (Main lighting)** is required when `training=true`.  
     *Evidence*: Enabled in R05 (training=true) and rewarded.  

2. **Large Meeting Requirements**  
   - **Device b (Door occupancy sign)** is required when `large_meeting=true`.  
     *Evidence*: Enabled in R05 (large_meeting=true) and rewarded.  

3. **Breakout Groups Requirements**  
   - **Device d (Video conferencing terminal)** is required when `breakout_groups=true`.  
     *Evidence*: Enabled in R05 (breakout_groups=true) and rewarded.  
   - **Device f (Shared whiteboard link)** is required when `breakout_groups=true`.  
     *Evidence*: Enabled in R05 (breakout_groups=true) and rewarded.  

**Unresolved Cases:**  
- **Device d (Video conferencing terminal)** is enabled in R05 despite `remote_attendees=false`. This suggests `breakout_groups=true` may override `remote_attendees` for device d, but this is untested.  
- **Device a (Main lighting)** is enabled in R05 (training=true), but no explicit policy links lighting to training. Alternative explanations (e.g., default setup) remain possible.  

**Excluded Possibilities:**  
- **Device c (Projector)** is not enabled in R05. Since `presentation=false` and `training=true`, this aligns with the policy that projectors are not required unless `presentation=true`.  
- **Device x (Background music)** and **y (Decorative lights)** are not enabled, consistent with no evidence of their relevance to the attributes in R05.  

**Applicability:**  
This skill applies to scenarios with `training=true`, `large_meeting=true`, `breakout_groups=true`, and `remote_attendees=false`. It does not address cases where attributes conflict (e.g., `breakout_groups=true` with `remote_attendees=true`).  

**Trajectory Cited:**  
- R05: Enabled devices a, b, d, e, f under conditions (training=true, large_meeting=true, breakout_groups=true). Outcome: `task_success=true`.
