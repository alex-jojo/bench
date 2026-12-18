---
name: multi-select-mr06-r18
description: |
  Skill: Device Requirements for Training with Presentation and Breakout Groups
---

### Skill: Device Requirements for Training with Presentation and Breakout Groups

**Supported Rules:**  
- **Main lighting (a)** is always required.  
- **Door occupancy sign (b)** is required for training sessions.  
- **Projector (c)** is required for presentations.  
- **Lectern amplification (e)** is required for presentations.  
- **Shared whiteboard link (f)** is required for breakout groups.  

**Applicability:**  
These rules apply when:  
- `training = true` (training session).  
- `presentation = true` (presentation planned).  
- `breakout_groups = true` (attendees split into groups).  
- `remote_attendees = false` (all in-person).  

**Unresolved Alternatives:**  
- **Video conferencing terminal (d)** was enabled but not rewarded, suggesting it is unnecessary here. However, its inclusion might be required in scenarios with remote attendees (though `remote_attendees = false` in this case).  
- **Decorative lights (y)** were enabled but not rewarded, indicating they are not required for this setup.  

**Evidence Cited:**  
- `training = true` and `presentation = true` necessitate `c` (projector) and `e` (lectern amplification).  
- `breakout_groups = true` necessitates `f` (shared whiteboard link).  
- `remote_attendees = false` rules out `d` (video conferencing terminal).  
- `large_meeting = false` (small group) and `training = true` support `b` (door occupancy sign) as required.  
- `a` (main lighting) is always required per the policy.  

**Outcome:**  
The trajectory failed due to enabling unnecessary devices (`d`, `y`). The correct on-list should have been `["a", "b", "c", "e", "f"]`.
