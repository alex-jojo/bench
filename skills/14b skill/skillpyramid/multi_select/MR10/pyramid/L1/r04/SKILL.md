---
name: multi-select-mr10-r04
description: |
  Provisional Skill for Meeting Setup with Reuse
---

### Provisional Skill for Meeting Setup with Reuse

**Supported Rules:**
- **Large meetings with remote attendees and presentations require:**  
  - **Main lighting (a)**  
  - **Door occupancy sign (b)**  
  - **Projector (c)**  
  - [reuse skill: enable-video-conferencing-for-remote-attendees | when: remote_attendees = true | provides: Video conferencing terminal (d) enabled]

**Evidence from Trajectory R04:**  
- Enabled devices `a`, `b`, `c` earned rewards (1 each), indicating they were required for the conditions:  
  - `large_meeting = true`  
  - `remote_attendees = true`  
  - `presentation = true`  
- **Lectern amplification (e)** was enabled first but earned **0 reward**, suggesting it was **not required** for this configuration. Its inclusion in the final on-list likely caused the task failure (`task_success = false`).  
- **Shared whiteboard link (f)** was never enabled, but the task failure does not confirm its necessity here (unresolved alternative).  

**Untested Possibilities:**  
- Whether `f` (shared whiteboard) is required for **presentations** without breakout groups (this case).  
- Whether `e` (lectern amplification) is required for **presentations** in general (evidence here rules it out for this setup).  

**Applicability:**  
This rule applies when `large_meeting`, `remote_attendees`, and `presentation` are true, and `training` and `breakout_groups` are false.  

**Unresolved Cases:**  
- The role of `f` in meetings with presentations (no evidence for or against in this case).  
- Potential overlap of `e` with other attributes (e.g., training sessions, which were false here).
