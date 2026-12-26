---
name: multi-select-mr06-r06
description: |
  Provisional Skill for Instance R06 with atomic device enablement delegation
---

### Provisional Skill for Instance R06

**Supported Rules**  
1. **Training sessions with breakout groups**: Delegates to [reuse skill: device-enablement-attributes | when: breakout_groups=true and training=true | provides: enables f (Shared whiteboard link) and e (Lectern amplification)].  
2. **Large meetings**: Delegates to [reuse skill: device-enablement-attributes | when: large_meeting=true | provides: enables a (Main lighting) and b (Door occupancy sign)].  
3. **Lectern amplification**: Delegates to [reuse skill: device-enablement-attributes | when: training=true | provides: enables e (Lectern amplification)].  

**Excluded Possibilities**  
- **Video conferencing terminal (d)** is not required when `remote_attendees=false` (all in-person).  
- **Projector (c)** is not needed when `presentation=false`.  

**Unresolved Cases**  
- **Decorative lights (y)** and **background music (x)** are untested and may depend on unstated preferences.  
- **Breakout_groups=true** might interact with other devices (e.g., `f` for whiteboards, but not confirmed for other attributes).  

**Citations**  
- Trajectory R06: Enabled devices `a`, `b`, `e`, `f` under conditions `training=true`, `large_meeting=true`, `breakout_groups=true`, `remote_attendees=false`, `presentation=false`.  
- Outcome: Task success confirms these devices were correct for the observed conditions.  

**Applicability**  
This skill applies to training sessions with large groups and breakout groups, but further data is needed to generalize beyond this case. The atomic device-enablement-attributes skill handles all attribute-driven device logic.
