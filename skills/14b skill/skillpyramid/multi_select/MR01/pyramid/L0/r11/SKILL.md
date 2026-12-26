---
name: multi-select-mr01-r11
description: |
  Provisional Skill for Instance R11
---

### Provisional Skill for Instance R11

**Supported Rules:**  
- **Enable Video Conferencing Terminal (d)** when `remote_attendees` is true (confirmed by reward for enabling d in this case).  
- **Enable Main Lighting (a)** and **Lectern Amplification (e)** when `training` is true (both were enabled and rewarded here).  
- **Enable Door Occupancy Sign (b)** when the room is in use (implied by the successful task, though not explicitly tied to a fact in this instance).  

**Applicability:**  
This combination of devices (a, b, d, e) was required for a **training session** with **remote attendees** but **no presentation** and **no breakout groups**. The evidence supports these four devices as necessary under these conditions.  

**Unresolved Alternatives:**  
- The role of `b` (Door Occupancy Sign) is not explicitly tied to any fact in this case. Alternative explanations (e.g., general room usage policy) remain possible.  
- No evidence rules out the need for other devices (e.g., `c` for projector or `f` for whiteboard) in similar scenarios, as this single example cannot establish universal requirements.  

**Cited Observations:**  
- Trajectory R11: Enabled `d`, `a`, `e`, `b` with rewards, and confirmed readiness successfully.  
- Outcome: `task_success` = true with final on-list `[a, b, d, e]`.  

**Note:** This skill applies only to the conditions observed here. Further testing is needed to confirm generalization.
