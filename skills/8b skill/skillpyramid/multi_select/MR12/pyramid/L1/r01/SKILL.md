---
name: multi-select-mr12-r01
description: |
  Provisional Skill: Device Requirements for Training with Breakout Groups (reused shared whiteboard link)
---

### Provisional Skill: Device Requirements for Training with Breakout Groups  

**Established Rules:**  
- [reuse skill: shared-whiteboard-link-for-breakout-groups | when: breakout_groups = true | provides: Shared whiteboard link (f)]  
- **Main lighting (a)** is enabled in this case, though its necessity is untested. It may be a default requirement for in-person meetings, but no evidence rules it out.  
- **Door occupancy sign (b)** is enabled, likely to indicate in-person attendance (since `remote_attendees` is false).  

**Ruled Out Possibilities:**  
- **Video conferencing terminal (d)** and **projector (c)** are not required here, as `remote_attendees` is false and `presentation` is false.  
- **Background music (x)** and **decorative lights (y)** are irrelevant to the recorded conditions.  

**Unresolved Alternatives:**  
- **Main lighting (a)** could be a default requirement for all in-person meetings, but the policy allows for exceptions.  
- **Door occupancy sign (b)** might serve a purpose beyond signaling attendance (e.g., accessibility or security), but no evidence confirms this.  

**Applicability:**  
This skill applies to training sessions with `breakout_groups` = true, `remote_attendees` = false, and `presentation` = false. It does not generalize to all training scenarios (e.g., may not apply to large meetings or presentations).  

**Citations:**  
- Trajectory R01: Enabled `f`, `b`, and `a` successfully.  
- Policy: Devices are required based on up to two attributes (e.g., `f` aligns with training and breakout groups).  
- Historical records: Training bookings start with all devices off, and the on-list must match required devices.
