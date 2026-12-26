---
name: multi-select-mr01-r02
description: |
  Provisional Skill for Instance R02
---

### Provisional Skill for Instance R02

**Supported Rules:**  
- **Enable Main lighting (a)** when `large_meeting` is true (observed in this case).  
- **Enable Door occupancy sign (b)** when `large_meeting` is true (observed here).  
- **Enable Projector (c)** when `presentation` is true (observed here).  
- **Enable Lectern amplification (e)** when `presentation` is true (observed here).  

**Applicability:**  
These rules apply to the specific conditions in this episode:  
- `large_meeting = true` (explicitly stated in the request).  
- `presentation = true` (explicitly stated in the request).  
- `remote_attendees = false`, `training = false`, `breakout_groups = false` (all explicitly stated).  

**Unresolved Alternatives:**  
- The necessity of `Door occupancy sign (b)` may depend on `large_meeting` alone, but this is untested in other scenarios.  
- Whether `Main lighting (a)` is required for all `large_meeting` cases (e.g., if lighting is always on for large groups) remains unconfirmed.  
- No evidence rules out the need for other devices (e.g., `Shared whiteboard link (f)`) in similar conditions.  

**Exclusions from Evidence:**  
- **Video conferencing terminal (d)** is not required when `remote_attendees = false` (as in this case).  
- **Background music (x)** and **Decorative lights (y)** are not required for this combination of attributes.  

**Citations:**  
- Trajectory R02: Enabled `a`, `b`, `c`, `e` successfully; `task_success = true`.  
- Attributes: `large_meeting = true`, `presentation = true`, `remote_attendees = false`, `training = false`, `breakout_groups = false`.  

**Note:** This skill is provisional. A single episode cannot establish universal rules (e.g., "always enable `b` for large meetings"). Alternative explanations (e.g., `b` might be required for all bookings) remain possible without further data.
