---
name: multi-select-mr04-r17
description: |
  Skill: Device Configuration for Training Sessions with Remote Attendees
---

### Skill: Device Configuration for Training Sessions with Remote Attendees

**Supported Rules:**
1. **Video Conferencing Terminal (d)** is **required** when `remote_attendees` is true.  
   - *Evidence:* Enabled in R17 (observation.reward=1) and likely necessary for remote access.  
2. **Shared Whiteboard Link (f)** is **required** when `breakout_groups` is true.  
   - *Evidence:* Enabled in R17 (observation.reward=1) and aligns with collaborative needs in breakout groups.  
3. **Lectern Amplification (e)** is **required** for `training` sessions.  
   - *Evidence:* Enabled in R17 (observation.reward=0, but no reward for redundant steps; likely necessary for audio in training).  

**Excluded Devices:**  
- **Door Occupancy Sign (b)** and **Decorative Lights (y)** are **not required** under these conditions.  
  - *Evidence:* Enabled in R17 but did not contribute to success (task_success=false).  

**Unresolved Alternatives:**  
- **Main Lighting (a)** and **Projector (c)** may be conditionally required.  
  - *Observation:* `a` was enabled in R17 but not confirmed as critical. `c` was never enabled, but its necessity for `training` or `presentation` (false here) is unclear.  

**Applicability:**  
- Apply rules for `remote_attendees`, `breakout_groups`, and `training` attributes.  
- Avoid assumptions about lighting or occupancy unless explicitly tied to attributes.  

**Caveat:**  
- A single episode (R17) cannot confirm *always* or *never* rules. Test with additional scenarios involving `large_meeting` or `presentation` to refine exclusions.
