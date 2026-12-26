---
name: multi-select-mr08-r13
description: |
  Provisional Skill: Device Configuration for Meetings
---

### Provisional Skill: Device Configuration for Meetings

**Supported Rules (Based on R13):**  
- **Video conferencing terminal (d)** is required when `remote_attendees` is true (some join remotely).  
- **Projector (c)** and **Main lighting (a)** are required when `presentation` is true.  
- **Shared whiteboard link (f)** is required when `breakout_groups` is true.  
- **Door occupancy sign (b)** is required when `large_meeting` is true.  
- **Lectern amplification (e)** is required for `presentation` or `breakout_groups` (unresolved ambiguity).  

**Applicability:**  
This configuration applies when:  
- `presentation` = true  
- `remote_attendees` = true  
- `large_meeting` = true  
- `breakout_groups` = true  
- `training` = false  

**Unresolved Alternatives:**  
- The inclusion of **lectern amplification (e)** is not definitively tied to a single attribute (could be for presentation audio, breakout group discussions, or both).  
- **Door occupancy sign (b)** might also be used for `training` sessions (not tested here).  
- Other device combinations (e.g., excluding `b` for `large_meeting`) are not ruled out by this data.  

**Evidence:**  
- R13 successfully enabled `a, b, c, d, e, f` under the above conditions.  
- No reward was given for redundant or incorrect enables, confirming the final set was exact.  

**Caveat:**  
A single example cannot establish universal rules. Alternative policies (e.g., `b` not required for `large_meeting` if occupancy is managed elsewhere) remain plausible.
