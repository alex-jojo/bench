---
name: multi-select-mr04-r11
description: |
  **Provisional Skill: Required Devices for Large In-Person Presentation**
---

**Provisional Skill: Required Devices for Large In-Person Presentation**  
Based on the trajectory and facts, the following rules are supported:  
- **Main lighting (a)** is required for a large in-person meeting (large_meeting = true).  
- **Projector (c)** is required for a presentation (presentation = true), but was untested in this instance (not enabled in the trajectory).  
- **Lectern amplification (e)** is required for a presentation (presentation = true).  
- **Shared whiteboard link (f)** is required for a presentation (unconfirmed in the trajectory, but enabled).  

**Unconfirmed Alternatives**:  
- **Video conferencing terminal (d)** was enabled but not required (remote_attendees = false).  
- **Background music (x)** was enabled but not required (no mention of music in the request).  

**Evidence Rules Out**:  
- **Door occupancy sign (b)** is not required for a large in-person meeting (no explicit need for occupancy indicators).  

**Unresolved Cases**:  
- The **projector (c)** was not enabled in the trajectory, leading to a failed outcome. This suggests it may be required, but the evidence does not definitively confirm it. Further testing is needed to resolve this ambiguity.  

**Trajectory ID**: R11  
**Observations**: Enabled devices included a, x, e, b, d, f, but the final on-list failed to include c (projector), which is critical for a presentation.
