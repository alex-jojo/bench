---
name: multi-select-mr06-r11
description: |
  Skill: Device Enablement for Large Meetings with Remote Attendees, Presentations, and Breakout Groups
---

### Skill: Device Enablement for Large Meetings with Remote Attendees, Presentations, and Breakout Groups

**Supported Rules:**  
1. **Video Conferencing Terminal (d):** Required when `remote_attendees` is true (confirmed by trajectory step 4, reward 1).  
2. **Projector (c):** Required for `presentation` (step 3, reward 1).  
3. **Shared Whiteboard Link (f):** Required for `breakout_groups` (step 2, reward 1).  
4. **Door Occupancy Sign (b):** Required for `large_meeting` (step 1, reward 1).  
5. **Main Lighting (a):** Always required (step 5, reward 1).  

**Applicability:**  
- These devices are enabled when **all** of the following are true:  
  - `large_meeting` = true  
  - `remote_attendees` = true  
  - `presentation` = true  
  - `breakout_groups` = true  
- `training` = false (no training session, so devices like `e` [lectern amplification] are excluded).  

**Unresolved Alternatives:**  
- **Background Music (x):** Not enabled, but the evidence does not confirm whether it is required or unnecessary. The trajectory’s success does not address this.  
- **Decorative Lights (y):** Not enabled, but no evidence rules it out for large meetings.  

**Evidence Cited:**  
- Trajectory R11’s steps (steps 1–5) enabled `b`, `f`, `c`, `d`, and `a`, with all rewards (1) confirming correctness. The final `ready()` call succeeded (task_success = true).  
- Historical policy: Devices are required based on attributes, not names.  

**Limitation:**  
This example does not establish a universal rule; other scenarios may vary. For instance, `decorative lights` (y) might be required in some large meetings.
