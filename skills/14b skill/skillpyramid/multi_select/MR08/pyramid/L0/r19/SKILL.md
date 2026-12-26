---
name: multi-select-mr08-r19
description: |
  Provisional Skill for Instance R19
---

### Provisional Skill for Instance R19

**Supported Rules:**  
- **Large meetings (large_meeting = true)** require **Main lighting (a)** and **Door occupancy sign (b)**.  
- **Breakout groups (breakout_groups = true)** require **Lectern amplification (e)** and **Shared whiteboard link (f)**.  

**Applicability:**  
These rules apply when the request specifies a large group with breakout groups, no presentation, no remote attendees, and no training. The required devices are **a, b, e, f**.  

**Observations:**  
- Enabling **a, b, e, f** was rewarded (steps 1, 2, 3, 5), indicating these are correct.  
- Enabling **y (Decorative lights)** was unrewarded (step 4), indicating it is **not required** in this scenario.  
- The final on-list included **y**, which caused the task to fail, confirming **y is excluded**.  

**Unresolved Alternatives:**  
- Whether **c (Projector)** or **d (Video conferencing terminal)** are ever required for breakout groups (not tested here).  
- Whether **x (Background music)** is required for large meetings (not tested here).  

**Evidence Summary:**  
- **Inclusion:** a (lighting), b (occupancy sign), e (amplification), f (whiteboard) are required.  
- **Exclusion:** y (decorative lights) is not required.  
- **Unresolved:** Other devices (c, d, x) are not tested in this case.  

**Citations:**  
- Trajectory R19: Steps 1–5 show rewards for a, b, e, f; step 4 shows no reward for y.  
- Outcome: Task failed due to extra device **y**.
