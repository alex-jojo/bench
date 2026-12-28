---
name: multi-select-mr02-r14
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Required Devices for Large Meetings with Remote Attendees and Breakout Groups**  
The observations establish that the following devices are required:  
- **d (Video conferencing terminal)**: Enabled due to `remote_attendees = true`.  
- **b (Door occupancy sign)**: Enabled for `large_meeting = true` (untested but inferred from trajectory).  
- **f (Shared whiteboard link)**: Enabled for `breakout_groups = true`.  
- **e (Lectern amplification)**: Enabled despite `presentation = false`, possibly for breakout group needs (untested).  
- **a (Main lighting)**: Always on (fixed policy, not tied to attributes).  

**Rules Established**:  
- **Remote attendees** require the **video conferencing terminal (d)**.  
- **Breakout groups** require **shared whiteboard (f)** and possibly **lectern amplification (e)** (untested).  
- **Large meetings** may require **door occupancy sign (b)** (untested).  
- **Main lighting (a)** is always on (fixed policy).  

**Unresolved Alternatives**:  
- **Lectern amplification (e)**: Enabled in the trajectory, but not explicitly tied to any attribute (e.g., breakout groups).  
- **Door occupancy sign (b)**: Enabled for `large_meeting = true`, but no attribute explicitly links it to this requirement.  
- **Main lighting (a)**: Always on, but no attribute explicitly dictates this (fixed policy).  

**Evidence Rules Out**:  
- **Projector (c)** and **lectern amplification (e)** are not required for `training = false` or `presentation = false`.  
- **Background music (x)** and **decorative lights (y)** are not enabled, ruling out their necessity for this booking.  

**Alternative Explanations**:  
- The **door occupancy sign (b)** might be a fixed policy requirement, not tied to attributes.  
- **Lectern amplification (e)** could be enabled for breakout group collaboration, even without a presentation.  

This skill reflects the trajectory’s confirmed devices but acknowledges unresolved dependencies between attributes and device requirements.
