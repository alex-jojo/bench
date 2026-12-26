---
name: multi-select-mr04-r16
description: |
  Provisional Skill for Instance R16
---

### Provisional Skill for Instance R16

**Supported Rules**  
- **Training + Presentation**: Enable **e (Lectern amplification)** and **d (Video conferencing terminal)**.  
- **Large Meeting**: Enable **a (Main lighting)** and **b (Door occupancy sign)**.  

**Applicability**  
These rules apply when:  
- `training = true` (explicitly stated in the request).  
- `presentation = true` (explicitly stated).  
- `large_meeting = true` (explicitly stated).  
- `remote_attendees = false` (everyone attends in person).  
- `breakout_groups = false` (group stays together).  

**Observations**  
- The successful final on-list included devices **a, b, d, e**.  
- No reward was given for enabling **c (Projector)** or **f (Shared whiteboard link)**, implying they were not required here.  
- The **video conferencing terminal (d)** was enabled despite `remote_attendees = false`, suggesting it may be required for **presentations** or **training** regardless of remote attendance (untested possibility).  

**Unresolved Alternatives**  
- The inclusion of **d (Video conferencing terminal)** may depend on `presentation` rather than `remote_attendees`, but this is not confirmed by other episodes.  
- The role of **a (Main lighting)** and **b (Door occupancy sign)** in `large_meeting` scenarios remains untested for smaller groups.  

**Excluded Possibilities**  
- Devices **c, f, x, y** are not required in this context.  
- No evidence supports `breakout_groups` or `remote_attendees` as triggers for any device here.  

**Citations**  
- Trajectory R16: Enabled `e`, `a`, `d`, `b` with task success.  
- Reward data confirms these four devices as the correct set for the given attributes.
