---
name: multi-select-mr09-r10
description: |
  Supported Rules
---

**Skill Output**  
The trajectory confirms that the following devices are required for the booking: **Main lighting (a)**, **Projector (c)**, **Video conferencing terminal (d)**, **Lectern amplification (e)**, and **Door occupancy sign (b)**.  

### Supported Rules  
1. **Training session (training = true)**: Requires the **Projector (c)** and **Lectern amplification (e)** for presentation support.  
2. **Remote attendees (remote_attendees = true)**: Requires the **Video conferencing terminal (d)**.  
3. **Small group (large_meeting = false)**: No evidence for requiring a **Shared whiteboard link (f)** or **Background music (x)**.  
4. **Presentation (presentation = true)**: Confirms **Lectern amplification (e)** is enabled.  
5. **Group remains together (breakout_groups = false)**: No evidence for requiring additional group-specific devices.  

### Excluded Possibilities  
- **Shared whiteboard link (f)** and **Background music (x)** are not enabled, as their necessity is not supported by the request or trajectory.  
- **Decorative lights (y)** are untested and not required.  

### Unresolved Alternatives  
- The **Door occupancy sign (b)** is enabled but not explicitly required by the request. Its inclusion may depend on venue policy, which is not fully specified in the evidence.  

### Key Evidence  
- The successful final on-list includes **a, c, d, e, b**, aligning with the training, presentation, and remote attendee requirements.  
- The trajectory’s outcome (task_success = true) validates these devices as correct.  

This skill reflects the trajectory’s decisions, preserving alternatives where evidence is insufficient.
