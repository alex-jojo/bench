---
name: multi-select-mr03-r03
description: |
  Provisional Skill for Instance R03
---

### Provisional Skill for Instance R03

**Supported Rules**  
When `training` is true, `presentation` is true, and `breakout_groups` is true (with `large_meeting` false and `remote_attendees` false), the required devices include:  
- **a (Main lighting)**  
- **b (Door occupancy sign)**  
- **c (Projector)**  
- **d (Video conferencing terminal)**  
- **f (Shared whiteboard link)**  

**Observations**  
- The successful final on-list in this episode confirms these devices were required under the described conditions.  
- The video conferencing terminal (`d`) was enabled despite `remote_attendees` being false, suggesting its use may be tied to breakout groups or presentation needs.  
- The shared whiteboard link (`f`) aligns with breakout group collaboration.  

**Unresolved Alternatives**  
- The inclusion of `d` (video conferencing terminal) and `b` (door occupancy sign) may not be universally required for all training sessions with similar attributes.  
- No evidence rules out the possibility that other devices (e.g., `x` or `y`) could be required in different configurations.  

**Cited Trajectory**  
- Episode R03: Task success confirmed with devices `a`, `b`, `c`, `d`, `f` enabled under conditions: `training=true`, `presentation=true`, `breakout_groups=true`, `large_meeting=false`, `remote_attendees=false`.  

**Applicability**  
This rule applies to scenarios matching the exact attribute combination in this episode. Further evidence is needed to generalize beyond this case.
