---
name: multi-select-mr12-r03
description: |
  Enables core collaboration devices for training sessions with breakout groups
---

**Skill:**  
For a training session with remote attendees, a presentation, and breakout groups, enable **Projector (c)**, **Video conferencing terminal (d)**, **Main lighting (a)**, and **Door occupancy sign (b)** via reuse. The shared whiteboard link (f) is handled by the dedicated skill `shared-whiteboard-link-for-breakout-groups` when `breakout_groups = true`.  

**Applicability:**  
- **Projector (c)**: Required for presentations (`presentation = true`).  
- **Video conferencing terminal (d)**: Required for remote attendees (`remote_attendees = true`) and training sessions (`training = true`).  
- **Main lighting (a)**: Likely needed for visibility during presentations and breakout groups.  
- **Door occupancy sign (b)**: Standard setup step for occupied rooms.  

**Unresolved Alternatives:**  
- The **door occupancy sign (b)** may not be strictly required by the attributes but is included as a standard setup step.  
- **Lectern amplification (e)** was not enabled, but its absence does not contradict the outcome.  

**Citations:**  
- Trajectory `R03` enables `c`, `d`, `a`, and `b` before calling `ready()`, achieving a successful outcome.  
- The attributes (`training = true`, `remote_attendees = true`, `presentation = true`, `breakout_groups = true`) align with the enabled devices.  

**Workflow:**  
1. [reuse skill: shared-whiteboard-link-for-breakout-groups | when: breakout_groups = true | provides: Shared whiteboard link (f)]  
2. Enable **Projector (c)** if `presentation = true`.  
3. Enable **Video conferencing terminal (d)** if `remote_attendees = true` or `training = true`.  
4. Enable **Main lighting (a)** if `presentation = true` or `breakout_groups = true`.  
5. Enable **Door occupancy sign (b)** as a standard setup step.  
6. Call `ready()` to confirm the room is prepared.  

**Verification:**  
Confirm all required devices (c, d, a, b) are included in the `on` array after calling `ready()`. The shared whiteboard link (f) must be confirmed via the reused skill's output.  

**Constraints / Guardrails:**  
- Only activates when `breakout_groups = true` (shared whiteboard link is handled by dedicated skill).  
- Does not apply to scenarios without breakout groups.  
- No dependencies on other devices beyond the specified conditions.  

**Output:**  
The room is equipped with core collaboration devices and the shared whiteboard link (via reuse), confirmed via `ready()`.
