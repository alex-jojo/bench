---
name: multi-select-mr06-r08
description: |
  **Skill: Provisional Device Requirements for Training Sessions with Remote Attendees and Presentations**
---

**Skill: Provisional Device Requirements for Training Sessions with Remote Attendees and Presentations**

**Supported Rules:**  
- **Video Conferencing Terminal (d):** Required when `remote_attendees` is true (confirmed by trajectory step 3, reward 1).  
- **Projector (c):** Required when `presentation` is true (confirmed by trajectory step 2, reward 1).  
- **Main Lighting (a):** Likely always required (enabled in step 4, reward 1; no explicit attribute rule, but standard for visibility).  
- **Lectern Amplification (e):** Required for presentations (enabled in step 5, reward 1; inferred from context).  

**Unresolved Alternatives:**  
- **Door Occupancy Sign (b):** Enabled in step 1 (reward 1), but its necessity is untested. The evidence does not explicitly link it to attributes like `remote_attendees` or `training`. It may be a default inclusion or a contextual choice.  

**Excluded Possibility:**  
- **Shared Whiteboard Link (f) and Background Music (x):** Not enabled, and the trajectory’s success confirms no need for these under the given conditions.  

**Applicability:**  
These rules apply to training sessions (`training = true`) with remote attendees (`remote_attendees = true`) and presentations (`presentation = true`). Breakout groups (`breakout_groups = false`) and small group size (`large_meeting = false`) do not affect this setup.  

**Citation:**  
Trajectory R08 steps 1–5 and the terminal success confirm the inclusion of devices `b`, `c`, `d`, `a`, and `e`. The exclusion of `f` and `x` is supported by the final on-list.
