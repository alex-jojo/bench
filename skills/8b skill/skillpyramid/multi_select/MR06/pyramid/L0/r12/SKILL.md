---
name: multi-select-mr06-r12
description: |
  Provisional Skill: Device Requirements for Large Meetings with Breakout Groups
---

### Provisional Skill: Device Requirements for Large Meetings with Breakout Groups

**Supported Rules:**  
- **Main Lighting (a)** is required for large meetings (`large_meeting = true`).  
- **Door Occupancy Sign (b)** is required for large meetings (`large_meeting = true`).  
- **Shared Whiteboard Link (f)** is required for breakout groups (`breakout_groups = true`).  

**Excluded Devices:**  
- **Projector (c)**, **Video Conferencing Terminal (d)**, **Lectern Amplification (e)**, and **Background Music (x)** are **not required** in this scenario. Their inclusion was flagged as unnecessary (reward = 0 for enabling).  

**Unresolved Alternatives:**  
- **Breakout Groups (f)** might require additional devices (e.g., projectors for sub-groups), but the evidence does not confirm this.  
- **Lectern Amplification (e)** could be relevant for speaker visibility, but its inclusion was not rewarded, suggesting it is not mandated here.  

**Evidence Cited:**  
- Trajectory R12: Enabling `c`, `d`, `e`, and `x` yielded reward = 0, indicating they are not required.  
- Final `ready()` call failed due to extra devices, confirming the necessity of excluding non-core equipment.  

**Applicability:**  
This rule set applies to large in-person meetings with breakout groups and no remote attendees or training sessions. Alternative scenarios (e.g., training sessions, remote participation) may require different devices.
