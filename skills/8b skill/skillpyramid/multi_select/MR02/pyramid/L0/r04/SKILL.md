---
name: multi-select-mr02-r04
description: |
  Provisional Skill: Device Configuration Rules for Training and Breakout Groups
---

### Provisional Skill: Device Configuration Rules for Training and Breakout Groups

**Supported Rules:**
1. **Training Sessions (training=true):**  
   - **Devices a and b must be turned on** if they were initially off.  
   - *Evidence:* In this case, `training` was true, and devices `a` and `b` were activated, earning reward points for correcting their states.  

2. **Breakout Groups (breakout_groups=true):**  
   - **Devices f and y must be turned off** if they were initially on.  
   - *Evidence:* When `breakout_groups` was true, devices `f` and `y` were deactivated, aligning with the policy.  

3. **Large Meetings (large_meeting=true):**  
   - **Device e remains on** if it was already on.  
   - *Evidence:* Device `e` was left on in the final state, matching the initial state, and no changes were needed.  

**Unresolved Alternatives:**  
- **Device e's state:** Could be governed by other attributes (e.g., `large_meeting`), but this case does not confirm or refute this.  
- **Device c/d:** Not addressed in this trajectory; their rules remain untested.  

**Excluded Possibilities:**  
- **Remote attendees (remote_attendees=false):** No evidence links device states to this attribute.  
- **Presentation (presentation=false):** No device changes correlate with this attribute.  

**Caveats:**  
- This skill applies to the observed conditions (`training=true`, `breakout_groups=true`). A single example cannot establish universal rules.  
- Other configurations (e.g., `large_meeting=false`) may require different policies.  

**Trajectory Reference:** R04 (steps 1–5, task_success=true).
