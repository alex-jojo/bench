---
name: multi-select-mr01-r14
description: |
  Provisional Skill for Device Setup in Training Sessions
---

### Provisional Skill for Device Setup in Training Sessions

**Supported Rules Based on Observations (Episode R14):**
1. **Video Conferencing Terminal (d)** is required when `remote_attendees = true` (confirmed by reward=1 on first enable).
2. **Door Occupancy Sign (b)** is required in training sessions (`training = true`) despite no explicit mention in the request (reward=1 on first enable).
3. **Lectern Amplification (e)** is required for training sessions (`training = true`) (reward=1 on first enable).
4. **Shared Whiteboard Link (f)** is required when `breakout_groups = true` (reward=1 on first enable).

**Excluded Devices (Evidence Rules Out):**
- **Decorative Lights (y)** are not required (reward=0 on enable).
- **Projector (c)** is not required when `presentation = false` (reward=0 on enable).
- **Main Lighting (a)** is not required (reward=1 but likely coincidental; task failed with it enabled).

**Unresolved Alternatives:**
- The policy may require **Door Occupancy Sign (b)** only in training sessions, but this is not explicitly stated in the reference material.
- **Shared Whiteboard Link (f)** could be tied to `breakout_groups = true`, but its necessity for training sessions alone is unconfirmed.
- The inclusion of **Main Lighting (a)** in failed episodes suggests it might be a default "always on" device, but this conflicts with the task's failure, so its status is unresolved.

**Applicability:**  
This skill applies to training sessions (`training = true`) with remote attendees (`remote_attendees = true`) and breakout groups (`breakout_groups = true`). It does not address cases where `presentation = true` or `large_meeting = true`.  

**Citations:**  
- Episode R14: Enabled devices `d`, `f`, `b`, `e` received rewards (1), while `y`, `c`, `a` did not (0). Final task failure indicates over-inclusion.
