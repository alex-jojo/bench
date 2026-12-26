---
name: multi-select-mr03-r01
description: |
  Provisional Skill for Instance R01
---

### Provisional Skill for Instance R01

**Supported Rules**  
When `presentation=true` and `large_meeting=true` with `remote_attendees=false` and `breakout_groups=false`, the required devices are:  
- **a (Main lighting)**: Likely for general illumination in a large group setting.  
- **b (Door occupancy sign)**: Activated to indicate room occupancy for large in-person gatherings.  
- **c (Projector)**: Required for the planned presentation.  
- **e (Lectern amplification)**: Necessary to support the presentation audio.  

**Exclusions**  
- **d (Video conferencing terminal)**: Not required because `remote_attendees=false`.  
- **f (Shared whiteboard link)**: Not needed as no training session (`training=false`) or breakout groups (`breakout_groups=false`).  
- **x/y (Background music/Decorative lights)**: No evidence of need for ambiance or non-essential lighting.  

**Unresolved Alternatives**  
- The policy does not clarify whether **a (Main lighting)** is universally required for `large_meeting=true` or only in conjunction with other attributes.  
- **b (Door occupancy sign)** might also be tied to `large_meeting=true`, but its necessity for smaller groups remains untested.  

**Cited Evidence**  
- Trajectory R01 successfully enabled `{a, b, c, e}` under the conditions `presentation=true`, `large_meeting=true`, `remote_attendees=false`, `training=false`, `breakout_groups=false`.  
- Exclusions of `{d, f, x, y}` align with the absence of corresponding attributes.  

**Applicability**  
This rule applies to regular meetings with presentations and large in-person groups. Untested scenarios (e.g., `large_meeting=true` without `presentation=true`) require further validation.
