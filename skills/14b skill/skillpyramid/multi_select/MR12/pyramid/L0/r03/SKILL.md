---
name: multi-select-mr12-r03
description: |
  Provisional Skill for Instance R03
---

### Provisional Skill for Instance R03

**Supported Rules:**  
- **Projector (c)** is required when `presentation` is true (observed in this case).  
- **Video conferencing terminal (d)** is required when `remote_attendees` is true (observed here).  
- **Main lighting (a)** and **door occupancy sign (b)** are enabled in this training session with breakout groups, suggesting they may be required for `training` or `breakout_groups` contexts.  

**Applicability:**  
The enabled devices (`a, b, c, d`) align with the conditions:  
- `presentation` (triggering projector),  
- `remote_attendees` (triggering video conferencing),  
- `training` (possibly triggering lighting and door sign).  

**Unresolved Alternatives:**  
- **Excluded possibilities:**  
  - `shared whiteboard link (f)` and `lectern amplification (e)` were not enabled, but this does not rule out their use in other scenarios (e.g., if `large_meeting` were true).  
  - `background music (x)` and `decorative lights (y)` are unrelated to the observed conditions.  
- **Untested possibilities:**  
  - Whether `door occupancy sign (b)` is required for `training` alone (not just with breakout groups).  
  - Whether `main lighting (a)` is always required for training sessions, regardless of other factors.  

**Evidence:**  
- Trajectory R03 confirmed success with `a, b, c, d` enabled under conditions: `presentation=true`, `remote_attendees=true`, `training=true`, `breakout_groups=true`, `large_meeting=false`.  
- No other historical episodes are provided to generalize beyond this case.  

**Note:** A single example cannot establish universal rules. Alternative explanations (e.g., `door occupancy sign` for general training use) remain plausible.
