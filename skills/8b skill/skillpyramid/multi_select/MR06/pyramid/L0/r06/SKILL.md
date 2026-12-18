---
name: multi-select-mr06-r06
description: |
  Provisional Skill: Training with Large Group and Breakout Groups
---

### Provisional Skill: Training with Large Group and Breakout Groups

**Supported Rules:**  
For a **training session** (`training = true`), **large group** (`large_meeting = true`), **no presentation** (`presentation = false`), and **breakout groups** (`breakout_groups = true`), the required devices are:  
- **a (Main lighting)**: Required for large groups and training sessions.  
- **e (Lectern amplification)**: Required for training sessions, possibly to support breakout group coordination.  
- **b (Door occupancy sign)**: Required for large meetings to manage room access.  
- **f (Shared whiteboard link)**: Required for breakout groups to enable collaborative tools.  

**Excluded Possibilities:**  
- **d (Video conferencing terminal)**: Not required because `remote_attendees = false` (all in-person).  
- **c (Projector)**: Not required because `presentation = false`.  

**Unresolved Alternatives:**  
- **y (Decorative lights)** and **x (Background music)**: Not tested in this case. Their necessity depends on unobserved factors (e.g., ambiance preferences) not addressed by the given attributes.  

**Evidence Basis:**  
- The trajectory’s successful outcome (`task_success = true`) confirms the correctness of the enabled devices (`a`, `e`, `b`, `f`) under the recorded conditions.  
- The policy’s fixed setup rules align with the enabled devices’ attributes, excluding `d` and `c` based on explicit conditions.  

**Applicability:**  
This rule applies only to the specific combination of `training = true`, `large_meeting = true`, `breakout_groups = true`, and `presentation = false`. It does not generalize to other scenarios (e.g., smaller groups or remote attendees).
