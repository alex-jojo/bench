---
name: multi-select-mr01-r10
description: |
  Provisional Skill for Instance R10
---

### Provisional Skill for Instance R10

**Supported Rules**  
For a **training session** with **large_meeting = true**, **remote_attendees = false**, **presentation = false**, and **breakout_groups = true**, the required devices are:  
- **a (Main lighting)**  
- **b (Door occupancy sign)**  
- **e (Lectern amplification)**  

**Evidence**  
- The successful outcome in **R10** confirms that enabling these devices and calling `ready()` met the policy requirements.  
- **Observation.reward = 1** for each of these devices during their first enablement, indicating they were required.  

**Unresolved Alternatives**  
- **Untested possibilities**: Other devices (e.g., `c` [Projector], `f` [Shared whiteboard link]) might be required in similar scenarios but were not tested here.  
- **Ruled out**: Devices not in the final on-list (e.g., `d` [Video conferencing terminal], `x` [Background music]) are **not required** in this specific case, as their absence did not trigger failure.  

**Applicability**  
This rule applies **only to training sessions** with the exact attributes in R10. A single example cannot establish universal rules (e.g., "always require `a` for training"). Alternative explanations (e.g., `b` being optional in other contexts) remain plausible.  

**Citations**  
- Trajectory R10: Steps enabled `a`, `b`, `e` with rewards, and `ready()` succeeded.  
- Outcome: `task_success = true` with on-list `["a", "b", "e"]`.
