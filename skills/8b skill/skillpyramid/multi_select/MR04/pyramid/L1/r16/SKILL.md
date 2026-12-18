---
name: multi-select-mr04-r16
description: |
  Skill: Device Requirements for Training Sessions with Large In-Person Groups and Presentations (with main lighting delegation)
---

### Skill: Device Requirements for Training Sessions with Large In-Person Groups and Presentations

**Purpose**  
Handles device requirements for training sessions with large in-person groups and presentations by delegating main lighting to a shared skill and enabling additional necessary devices.

**When to Use**  
When `training` is true, `large_meeting` is true, `presentation` is true, and `remote_attendees` is false.

**Inputs / Expected Context**  
- `training` = true  
- `large_meeting` = true  
- `presentation` = true  
- `remote_attendees` = false  

**Workflow**  
1. [reuse skill: main-lighting-enabling | when: training and large_meeting and presentation and remote_attendees is false | provides: Main lighting]  
2. Enable device `b` (Door occupancy sign)  
3. Enable device `d` (Video conferencing terminal)  
4. Enable device `e` (Lectern amplification)  
5. Confirm room readiness with `ready()`  

**Verification**  
- Main lighting (a) must be confirmed via the reused skill.  
- Door occupancy sign (b), Video conferencing terminal (d), and Lectern amplification (e) must be in the on-list.  
- The final `ready()` call must succeed (`task_success = true`).  

**Constraints / Guardrails**  
- Main lighting (a) is now delegated to the shared skill and cannot be omitted.  
- This skill assumes the shared skill (`main-lighting-enabling`) is always available and correctly configured.  
- Other devices (b, d, e) are required for this specific scenario.  

**Output**  
The on-list must include:  
- Main lighting (a) via delegation  
- Door occupancy sign (b)  
- Video conferencing terminal (d)  
- Lectern amplification (e)  
Confirmed readiness (`task_success = true`).
