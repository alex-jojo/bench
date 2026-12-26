---
name: multi-select-mr01-r13
description: |
  Provisional Skill for Instance R13
---

### Provisional Skill for Instance R13

**Supported Rules**  
- **Projector (c)** is required when a presentation is planned (`presentation = true`).  
- **Lectern amplification (e)** is required when a presentation is planned (`presentation = true`).  
- **Door occupancy sign (b)** is required for large meetings (`large_meeting = true`).  

**Excluded Devices**  
- **Video conferencing terminal (d)** is not required when `remote_attendees = false` (all in-person).  
- **Background music (x)** and **Main lighting (a)** are not required in this scenario, as their inclusion led to a failed final on-list.  

**Unresolved Alternatives**  
- The policy does not clarify whether **decorative lights (y)** or **shared whiteboard link (f)** are ever required for breakout groups (`breakout_groups = true`).  
- The role of **shared whiteboard link (f)** in breakout groups remains untested in this episode.  

**Evidence**  
- Enabled `c` (reward +1), `e` (reward +1), and `b` (reward +1) during the trajectory.  
- Enabled `d`, `x`, and `a` but received 0 rewards, suggesting they were unnecessary.  
- Final on-list included extra devices (`a`, `x`), causing `task_success = false`.  

**Applicability**  
This rule applies to large meetings with presentations and no remote attendees. Alternative conditions (e.g., training sessions, remote attendees) may alter device requirements.
