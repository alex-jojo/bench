---
name: multi-select-mr06-r14
description: |
  Skill: Device Configuration for Training with Remote Attendees and Presentation
---

### Skill: Device Configuration for Training with Remote Attendees and Presentation

**Supported Rules:**  
1. **Required Devices:**  
   - **Main lighting (a):** Always required (baseline).  
   - **Door occupancy sign (b):** Required for large meetings (`large_meeting = true`).  
   - **Projector (c):** Required for presentations (`presentation = true`).  
   - **Video conferencing terminal (d):** Required for remote attendees (`remote_attendees = true`).  
   - **Lectern amplification (e):** Required for training sessions (`training = true`).  

2. **Excluded Device:**  
   - **Background music (x):** Unnecessarily enabled in this case (reward = 0), indicating it is not required under the given conditions.  

3. **Unresolved Alternative:**  
   - **Shared whiteboard link (f):** Not explicitly addressed in the trajectory. Its necessity depends on breakout groups (`breakout_groups = false`), which are not required here. However, the policy does not explicitly rule out its use for training sessions.  

**Evidence:**  
- The trajectory enabled `x` (background music) but received a reward of 0, confirming it is not required.  
- The final on-list included `x`, leading to a failed task, implying the correct set excludes it.  
- All other devices align with the conditions (`large_meeting`, `remote_attendees`, `training`, `presentation`).  

**Applicability:**  
This rule set applies to training sessions with large groups, remote attendees, and presentations. It does not apply to scenarios requiring breakout groups or background music.  

**Unresolved Case:**  
The role of `f` (shared whiteboard link) remains ambiguous. While `breakout_groups = false` suggests it is unnecessary, the policy does not explicitly state it is always excluded. Further testing would clarify its necessity.  

**Trajectory Reference:**  
- Step 5 (enabling `x`) and the final outcome (`task_success = false`) confirm `x` is excluded.  
- Steps 1–4 and 6–7 align with the required devices.
