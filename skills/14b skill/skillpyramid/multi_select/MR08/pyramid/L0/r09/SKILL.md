---
name: multi-select-mr08-r09
description: |
  Provisional Skill for Instance R09
---

### Provisional Skill for Instance R09

**Supported Rules**  
- **Always required**:  
  - `a` (Main lighting) for `large_meeting = true`.  
  - `b` (Door occupancy sign) for `large_meeting = true` or `remote_attendees = true`.  
  - `d` (Video conferencing terminal) for `remote_attendees = true`.  
  - `e` (Lectern amplification) for `breakout_groups = true`.  
  - `f` (Shared whiteboard link) for `breakout_groups = true`.  

**Excluded Possibilities**  
- `c` (Projector) is **not required** when `presentation = false`.  
- `x` (Background music) and `y` (Decorative lights) are **not required** in this configuration.  

**Unresolved Alternatives**  
- The combination of `large_meeting = true` and `breakout_groups = true` may require additional devices (e.g., `c` for breakout group presentations), but this case does not test such scenarios.  
- The role of `b` (Door occupancy sign) in `remote_attendees = true` cases remains untested in isolation.  

**Evidence**  
- Trajectory R09 confirms success with `on = [a, b, d, e, f]` under conditions:  
  - `large_meeting = true`, `remote_attendees = true`, `breakout_groups = true`, `presentation = false`, `training = false`.  
- No reward was given for enabling `c` (Projector), implying it is not required here.  

**Applicability**  
This rule applies to bookings with `large_meeting = true`, `remote_attendees = true`, and `breakout_groups = true`. Other attribute combinations (e.g., `training = true`) may alter device requirements.
