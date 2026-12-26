---
name: multi-select-mr12-r18
description: |
  Provisional Skill for Instance R18
---

### Provisional Skill for Instance R18

**Supported Rules**  
- **Video conferencing terminal (d)** is required when `remote_attendees = true` (observed in this case).  
- **Projector (c)** is required when `presentation = true` (observed here).  
- **Main lighting (a)** is likely always required for meetings (enabled with reward 1).  
- **Lectern amplification (e)** may be required for presentations (enabled, but reward 0 suggests ambiguity).  

**Excluded Possibilities**  
- **Door occupancy sign (b)** and **shared whiteboard link (f)** are not required in this context (enabled with 0 reward; task failure implies they were unnecessary).  

**Unresolved Alternatives**  
- The role of **lectern amplification (e)** and **main lighting (a)** remains partially unclear (reward 0 for e; reward 1 for a may not confirm necessity).  
- No evidence confirms whether **breakout_groups** or **large_meeting** status affects device requirements here.  

**Cited Observations**  
- Task failure in R18 after enabling `b`, `f`, and others suggests these were extraneous.  
- Rewards for `d`, `c`, and `a` indicate their inclusion was correct for this scenario.  

**Applicability**  
This skill applies to regular meetings with `presentation = true` and `remote_attendees = true`. Alternative configurations (e.g., training sessions, breakout groups) require separate validation.
