---
name: multi-select-mr12-r18
description: |
  Provisional Skill: Device Requirements Based on Attributes with Shared Whiteboard Link
---

### Provisional Skill: Device Requirements Based on Attributes  

**Supported Rules:**  
1. **Video Conferencing Terminal (d)** is required when `remote_attendees` is true.  
   - *Evidence:* Enabled in the trajectory (reward 1), and the request specifies remote attendees.  
   - *Excluded:* Not ruled out by observations, but confirmed as necessary.  

2. **Projector (c)** is required when `presentation` is true.  
   - *Evidence:* Enabled in the trajectory (reward 1), and the request explicitly mentions a presentation.  
   - *Excluded:* No conflicting evidence.  

3. **Main Lighting (a)** is required for all meetings.  
   - *Evidence:* Enabled in the trajectory (reward 1), and the policy allows "always required" devices.  
   - *Excluded:* No evidence contradicts this.  

**Workflow:**  
1. **Enable "Main Lighting" (a)** as a foundational requirement.  
2. **Enable "Video Conferencing Terminal" (d)** if `remote_attendees` is true.  
3. **Enable "Projector" (c)** if `presentation` is true.  
4. [reuse skill: shared-whiteboard-link-for-breakout-groups | when: breakout_groups = true | provides: enable device f]  
5. **Verify** the final on-list includes all enabled devices.  

**Verification:**  
Confirm `a`, `d` (if applicable), `c` (if applicable), and `f` (if `breakout_groups` = true) are included in the `on` array after calling `ready()`.  

**Constraints / Guardrails:**  
- Only enables `d`, `c`, and `f` under their specified conditions.  
- Does not include optional devices like `b` (door occupancy sign) or `e` (lectern amplification) unless explicitly required.  
- Delegates whiteboard link activation to the dedicated skill for breakout groups.  

**Output:**  
The room setup includes lighting, video conferencing (if needed), projector (if needed), and shared whiteboard link (if breakout groups are active).
