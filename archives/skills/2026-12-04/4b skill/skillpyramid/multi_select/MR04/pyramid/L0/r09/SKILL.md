---
name: multi-select-mr04-r09
description: |
  **Provisional Skill: Room Setup for Large Meeting with Presentation**
---

**Provisional Skill: Room Setup for Large Meeting with Presentation**  
**Supported Rules:**  
- **Presentation (true)**: Devices `a` and `e` are on. `a` (likely audio/video) and `e` (possibly audio) are required for presentation.  
- **Large Meeting (true)**: Device `b` (standard lighting or AV) is on, aligning with larger group needs.  
- **No Breakout Groups (false)**: Devices `d` and `x` are off, avoiding unnecessary setup for split groups.  

**Evidence for Inclusion:**  
- `a` and `e` are turned on after initial off states, rewarding their correct activation (steps 1, 3).  
- `b` remains on, matching the initial state, suggesting it is always required.  

**Evidence for Exclusion:**  
- `d` and `x` are turned off, despite initial on states, ruling out their necessity for this booking.  

**Unresolved Alternatives:**  
- Device `x` could be required for a different attribute (e.g., remote attendees), but `remote_attendees` is false, so this is untested.  
- Device `d` might relate to large meetings, but its off state aligns with the policy’s exclusion of non-essential devices.  

**Final State:**  
Devices `a`, `b`, and `e` are on; `d` and `x` are off, matching the task’s success.
