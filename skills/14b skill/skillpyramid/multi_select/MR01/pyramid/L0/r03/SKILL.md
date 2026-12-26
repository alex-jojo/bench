---
name: multi-select-mr01-r03
description: |
  Provisional Skill for Instance R03
---

### Provisional Skill for Instance R03

**Supported Rules (Confirmed Inclusions):**  
- **Video conferencing terminal (d)** is required when `remote_attendees` is true (observed in R03).  
- **Projector (c)** is required when `presentation` is true (observed in R03).  
- **Main lighting (a)** and **door occupancy sign (b)** are required for `large_meeting` (observed in R03).  
- **Lectern amplification (e)** is required for `training` (observed in R03).  

**Excluded Possibilities (Confirmed Omissions):**  
- **Shared whiteboard link (f)**, **background music (x)**, and **decorative lights (y)** are not required in this scenario (not enabled in R03).  

**Unresolved Alternatives:**  
- The policy may vary for attributes like `breakout_groups` (false in R03) or combinations of attributes not tested here.  
- No evidence rules out the need for `f`, `x`, or `y` in other scenarios with different attribute combinations.  

**Applicability:**  
This rule applies to bookings with `training`, `presentation`, `remote_attendees`, and `large_meeting` true. It does not address cases with `breakout_groups` or smaller groups.  

**Citations:**  
- Trajectory R03: Enabled devices `d`, `a`, `c`, `b`, `e` with `task_success` true.  
- Observations: `remote_attendees`, `presentation`, `training`, `large_meeting` all true in the initial request.  

**Note:** A single example cannot establish universal rules. Alternative configurations may exist for overlapping attributes.
