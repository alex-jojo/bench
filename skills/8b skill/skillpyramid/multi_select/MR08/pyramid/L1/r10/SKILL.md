---
name: multi-select-mr08-r10
description: |
  Provisional Skill: Device Requirements for Large Meetings with Presentations with Remote Attendees
---

### Provisional Skill: Device Requirements for Large Meetings with Presentations with Remote Attendees

**Supported Rules**  
1. **Large Meeting (large_meeting = true)**  
   - Enable **Main lighting (a)** and **Door occupancy sign (b)**.  
   - *Evidence*: In the trajectory (R10), large_meeting is true, and devices **a** and **b** were enabled. These are explicitly required for large gatherings to ensure visibility and crowd management.  

2. **Presentation (presentation = true)**  
   - Enable **Projector (c)** and **Lectern amplification (e)**.  
   - *Evidence*: The trajectory (R10) shows that a presentation was planned, and devices **c** and **e** were enabled. These are directly tied to presentation needs (visual display and audio support).  

3. **Remote Attendees (remote_attendees = true)**  
   - [reuse skill: video-conferencing-terminal-for-remote-attendees | when: remote_attendees = true | provides: enables device d]  
   - *Evidence*: Multiple skills consistently enable device **d** when remote_attendees is true, confirming it as a shared atomic capability. This aligns with the documented pattern in the reference skill.  

**Unresolved Alternatives**  
- **Main lighting (a)** might be required for all meetings, not just large ones. However, the evidence here ties its use to the large_meeting attribute.  
- **Door occupancy sign (b)** could also be required for remote attendees (remote_attendees = true), but this case explicitly states remote_attendees is false.  
- **Lectern amplification (e)** might be required for training sessions (training = true), but this case specifies training is false.  

**Excluded Possibilities**  
- **Video conferencing terminal (d)** and **Shared whiteboard link (f)** are not required here, as remote_attendees is false and breakout_groups is false.  
- **Background music (x)** and **Decorative lights (y)** are not required, as no attributes in the request suggest their necessity.  

**Applicability**  
This skill applies to scenarios where **large_meeting = true** and **presentation = true**. It includes an additional rule for **remote_attendees = true** to enable the video conferencing terminal via reuse.  

**Citations**  
- Trajectory R10: Enabled **a, b, c, e** for a large meeting with a presentation.  
- Policy: Devices are required according to at most two attributes.  
- Reference: video-conferencing-terminal-for-remote-attendees (shared atomic capability for remote_attendees = true).
