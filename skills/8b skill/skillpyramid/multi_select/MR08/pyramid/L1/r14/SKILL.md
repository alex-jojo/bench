---
name: multi-select-mr08-r14
description: |
  Skill: Provisional Device Requirements for Training with Remote Attendees and Breakout Groups
---

### Skill: Provisional Device Requirements for Training with Remote Attendees and Breakout Groups

**Supported Rules:**  
1. [reuse skill: video-conferencing-terminal-for-remote-attendees | when: remote_attendees = true | provides: enables device d]  
2. **Shared Whiteboard Link (f)** is required when **breakout_groups** is true.  
   - *Evidence:* Enabled in the trajectory (step 1), matching the "split into breakout groups" condition.  
3. **Lectern Amplification (e)** is required for **training** sessions.  
   - *Evidence:* Enabled in the trajectory (step 3), consistent with the "training session" attribute.  
4. **Main Lighting (a)** is required for **training** sessions or **breakout groups**.  
   - *Evidence:* Enabled in the trajectory (step 5), likely to ensure visibility during collaborative activities.  
5. **Door Occupancy Sign (b)** is required when **remote_attendees** is true.  
   - *Evidence:* Enabled in the trajectory (step 4), possibly to indicate room use for hybrid attendance.  

**Unresolved Alternatives:**  
- **Door Occupancy Sign (b):** While enabled, its necessity is not explicitly tied to a single attribute. It could be required for **training** sessions (to signal room availability) or **remote_attendees** (to manage in-person access). Further evidence is needed to confirm the exact rule.  
- **Main Lighting (a):** Enabled but not explicitly tied to any attribute. It may be a default requirement for all meetings, though the policy allows for device rules based on up to two attributes.  

**Excluded Possibilities:**  
- **Projector (c):** Not enabled, and the absence is not contradicted by the trajectory. The lack of a presentation (presentation is false) likely rules out its necessity.  
- **Background Music (x):** Not enabled, and no evidence supports its inclusion for the given conditions.  

**Applicability:**  
This skill applies to **training sessions** with **remote_attendees** and **breakout_groups**, where **presentation** is false. It does not apply to meetings without training, large groups, or no remote attendance.  

**Citations:**  
- Trajectory ID: R14  
- Observations: Steps 1–5 and the final `ready()` call confirm the enabled devices.  
- Policy: Devices are evaluated based on attributes (training, remote_attendees, breakout_groups).
