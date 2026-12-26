---
name: multi-select-mr04-r09
description: |
  Provisional Skill for Room Setup
---

### Provisional Skill for Room Setup

**Supported Rules:**
- **Video conferencing terminal (d)** is required when `remote_attendees` is true.  
  *Evidence*: Enabled in R09 (reward +1) due to remote attendees.  
- **Lectern amplification (e)** is required when `training` is true.  
  *Evidence*: Enabled in R09 (reward +1) for a training session.  
- **Door occupancy sign (b)** is required when `large_meeting` is true.  
  *Evidence*: Enabled in R09 (reward +1) for a large group.  
- **Main lighting (a)** is always required.  
  *Evidence*: Enabled in R09 (reward +1) with no explicit condition.  

**Unresolved Cases:**
- **Background music (x)** and **shared whiteboard link (f)** are not required in this context.  
  *Evidence*: Enabling x (reward 0) and f (reward 0) in R09 contributed to task failure.  

**Excluded Possibilities:**
- **Decorative lights (y)** are not required for this setup.  
  *Evidence*: Never enabled in R09 or other episodes.  

**Unresolved Alternatives:**
- The failure in R09 might indicate missing required devices (e.g., no explicit rule for `presentation` or `breakout_groups`).  
- The role of `main lighting (a)` as an always-on device is not universally confirmed (e.g., could be context-dependent).  

**Applicability:**  
Use the above rules for future tasks with matching attributes. Avoid enabling untested devices (e.g., x, f) unless explicitly required by new evidence.
