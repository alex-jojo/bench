---
name: multi-select-mr07-r08
description: |
  Provisional Skill for Instance R08 with lighting delegation
---

### Provisional Skill for Instance R08

**Supported Rules (Established by Observations):**  
- **Device `d` (Video conferencing terminal)** is required when **remote_attendees** is true.  
  - *Evidence:* Enabled in R08 (rewarded) due to "some people will join remotely."  
- **Device `c` (Projector)** and **device `e` (Lectern amplification)** are required when **presentation** is true.  
  - *Evidence:* Both were enabled in R08 (rewarded) for the planned presentation.  
- **Device `f` (Shared whiteboard link)** is required when **breakout_groups** is true.  
  - *Evidence:* Enabled in R08 (rewarded) for the breakout groups.  

**Unresolved Alternatives (Not Confirmed by Evidence):**  
- **Device `b` (Door occupancy sign)** was enabled in R08 but its inclusion is not directly tied to any specific attribute (e.g., `training`, `large_meeting`, or `breakout_groups`).  
  - *Possibility:* The door sign (`b`) may be triggered by `training` (as in R08).  
  - *Unconfirmed:* No evidence rules out this device in other scenarios (e.g., a training session without breakout groups might still need `b`).  

**Excluded Possibilities (Ruled Out by Evidence):**  
- No observations support **always-on** or **never-on** rules for any device. For example, `d` was required in R08 due to remote attendees, but this does not imply it is required for all remote sessions (e.g., a small meeting with no presentation might not need `d`).  

**Applicability:**  
This skill applies to training sessions with remote attendees, presentations, and breakout groups. Alternative explanations (e.g., `b` being part of a fixed setup) remain plausible but unverified.  

**Citations:**  
- R08: `d`, `c`, `e`, `f` were rewarded for their alignment with `remote_attendees`, `presentation`, and `breakout_groups`.  
- R08: `a` and `b` were enabled but their necessity is unresolved.  
- [reuse skill: enable-main-lighting-on-room-ready | when: room readiness | provides: main lighting activation]
