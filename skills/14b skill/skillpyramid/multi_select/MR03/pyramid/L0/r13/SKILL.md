---
name: multi-select-mr03-r13
description: |
  Provisional Skill for Instance R13
---

### Provisional Skill for Instance R13

**Supported Rules**  
When `training` is true and `breakout_groups` is true, the required devices include:  
- **Main lighting (a)**  
- **Door occupancy sign (b)**  
- **Video conferencing terminal (d)**  
- **Shared whiteboard link (f)**  

This is inferred from the successful episode where these devices were enabled and confirmed as correct under the conditions:  
- `training = true`  
- `breakout_groups = true`  
- `large_meeting = false`  
- `remote_attendees = false`  
- `presentation = false`  

**Unresolved Alternatives**  
- The inclusion of **video conferencing terminal (d)** is untested in scenarios without `breakout_groups` or `remote_attendees`.  
- **Main lighting (a)** and **door occupancy sign (b)** may be required in other contexts (e.g., `large_meeting = true`), but this episode does not confirm or refute that.  
- Devices **c (Projector)**, **e (Lectern amplification)**, **x (Background music)**, and **y (Decorative lights)** were not enabled here, but their exclusion does not rule out their necessity in other configurations (e.g., `presentation = true`).  

**Evidence-Based Exclusions**  
- The failure to enable **c**, **e**, **x**, or **y** in this case does not prove they are never required.  
- The inclusion of **d** and **f** does not confirm they are always required for `training` or `breakout_groups`.  

**Applicability**  
This rule applies only to scenarios matching the observed attributes (`training = true`, `breakout_groups = true`). Other conditions (e.g., `presentation = true`, `remote_attendees = true`) may alter device requirements.  

**Cited Trajectory**  
- Episode R13: Enabled `a`, `b`, `d`, `f` successfully under the given conditions.
