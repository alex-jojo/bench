---
name: multi-select-mr06-r09
description: |
  Skill: Device Requirements for Small Group Meetings with Remote Attendees and Presentations
---

### Skill: Device Requirements for Small Group Meetings with Remote Attendees and Presentations

**Supported Rules:**  
1. **Main Lighting (a)** is always required for any meeting, regardless of attributes.  
2. **Video Conferencing Terminal (d)** is required when `remote_attendees` is true.  
3. **Projector (c)** is required when `presentation` is true.  

**Applicability:**  
- Applies to cases where `large_meeting` is false, `training` is false, and `breakout_groups` is false.  
- **Excludes** devices like `e` (Lectern amplification), `f` (Shared whiteboard link), and `b` (Door occupancy sign), which were enabled in the trajectory but received **zero reward**, indicating they are **not required** under these conditions.  

**Unresolved Cases:**  
- **Lectern amplification (e)**: The trajectory enabled it but received no reward, suggesting it is **not required** for a small group with a presentation. However, if the presentation involves audio-heavy content (e.g., speeches), it might be needed. This remains unresolved.  
- **Shared whiteboard link (f)**: Enabled but unnecessary, possibly due to the presence of a projector for visual content.  
- **Door occupancy sign (b)**: Enabled but unrelated to the stated attributes, indicating it may not follow the fixed setup policy.  

**Evidence:**  
- Trajectory **R09** enabled `a`, `d`, `c` (rewarded 1 each) and `e`, `f`, `b` (rewarded 0). The final failure confirms **extra devices** (e, f, b) were unnecessary.  
- **Policy alignment**: `d` (remote_attendees = true) and `c` (presentation = true) are required, while `a` is always on.  

**Untested Possibility:**  
- Could `e` be required if the presentation involves live audio (e.g., Q&A)? The evidence does not confirm this.  

**Rule Summary:**  
- **Required**: `a`, `d`, `c` (always or based on attributes).  
- **Excluded**: `e`, `f`, `b` (no reward, likely unnecessary).  
- **Reserve**: Further testing is needed for `e` in audio-intensive scenarios.
