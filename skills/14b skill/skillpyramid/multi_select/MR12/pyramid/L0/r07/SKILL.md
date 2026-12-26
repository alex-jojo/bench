---
name: multi-select-mr12-r07
description: |
  Provisional Skill for Instance R07
---

### Provisional Skill for Instance R07

**Supported Rules:**  
- **Enable Main lighting (a), Door occupancy sign (b), and Projector (c)** when `training` is true and `presentation` is true.  
  - **Evidence:** In trajectory R07, these three devices were enabled and confirmed as required for a training session with a presentation (`training=true`, `presentation=true`). The final on-list `["a", "b", "c"]` achieved task success.  

**Applicability:**  
- This rule applies to scenarios where a **training session** includes a **presentation** and **all attendees are in person** (as in R07).  
- **Unresolved Alternatives:**  
  - It is unclear whether `Main lighting (a)` is required for all training sessions or only when combined with a presentation.  
  - The role of `Door occupancy sign (b)` may depend on venue-specific policies not tested here.  

**Excluded Possibilities:**  
- **No evidence** supports requiring `Video conferencing terminal (d)` or `Shared whiteboard link (f)` in this case (both were excluded despite `presentation=true`).  
- **Remote attendees (remote_attendees=false)** and **breakout groups (breakout_groups=false)** did not trigger additional device requirements here.  

**Limitations:**  
- A single example cannot confirm these rules as universal. Other instances may require different device combinations based on attributes like `large_meeting` or `remote_attendees`.  
- Alternative explanations (e.g., venue-wide defaults for `a` and `b`) remain plausible but untested.  

Cite: Trajectory R07 steps 1–4, outcome `task_success=true`.
