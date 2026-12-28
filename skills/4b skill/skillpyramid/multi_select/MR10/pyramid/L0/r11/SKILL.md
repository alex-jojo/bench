---
name: multi-select-mr10-r11
description: |
  Supported Rules
---

**Skill Output**  
The trajectory confirms that devices **a (Main lighting)**, **b (Door occupancy sign)**, **c (Projector)**, and **d (Video conferencing terminal)** are required for the booking.  

### Supported Rules  
1. **Presentation (true)** → **Projector (c)** is enabled (required for visual content).  
2. **Remote_attendees (true)** → **Video conferencing terminal (d)** is enabled (required for remote participation).  
3. **Large_meeting (false)** and **Breakout_groups (false)** → No additional devices are needed for group size or segmentation.  
4. **Door occupancy sign (b)** is enabled, likely to indicate room availability for remote attendees.  

### Excluded Possibilities  
- **Shared whiteboard link (f)** and **Background music (x)** are not enabled. The request does not mention a whiteboard or music, so these are not required.  

### Unresolved Alternatives  
- **Lectern amplification (e)** is untested. The presence of a presentation might suggest it, but the trajectory does not enable it, leaving it unresolved.  

### Applicability  
The policy aligns with the observed trajectory: devices are enabled based on explicit needs (presentation, remote attendees) and contextual cues (door sign for remote access). No device is enabled beyond the evidence.  

**Trajectory ID**: R11, **Observations**: Steps 1–5 confirm the on-list [a, b, c, d] with task_success: true.
