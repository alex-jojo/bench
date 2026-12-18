---
name: multi-select-mr06-r02
description: |
  Provisional Skill: Device Requirements for Training Sessions with Breakout Groups and Remote Attendees
---

### Provisional Skill: Device Requirements for Training Sessions with Breakout Groups and Remote Attendees

**Supported Rules:**  
1. **Main Lighting (a)** is always required for any meeting, including training sessions.  
2. **Projector (c)** is required when a **presentation** is planned (true) and for **training** sessions.  
3. **Video Conferencing Terminal (d)** is required when **remote_attendees** are present (true) and for **training** sessions.  
4. **Lectern Amplification (e)** is required for **presentations** (true) and **training** sessions.  
5. **Shared Whiteboard Link (f)** is required when **breakout_groups** are planned (true) and for **training** sessions.  
6. **Door Occupancy Sign (b)** is required for **training** sessions and when **remote_attendees** are present (true).  

**Applicability:**  
These rules apply specifically to the recorded conditions:  
- `training = true`  
- `presentation = true`  
- `remote_attendees = true`  
- `breakout_groups = true`  
- `large_meeting = false`  

**Unresolved Alternatives:**  
- **Door Occupancy Sign (b):** While enabled in the trajectory, its necessity is not explicitly tied to the attributes in the policy. It may be required by default for all meetings or only under specific conditions not fully specified in the evidence.  
- **Background Music (x) or Decorative Lights (y):** Not enabled in the trajectory, but their inclusion could depend on untested factors (e.g., ambient lighting preferences).  

**Evidence Cited:**  
- Trajectory `R02` enabled devices `a`, `c`, `d`, `e`, `f`, and `b` successfully, with a final `ready()` call confirming the setup.  
- The reward system validated each step (reward = 1) for the enabled devices, indicating alignment with the policy.  

**Excluded Possibilities:**  
- **Large Meeting (large_meeting = false):** The policy explicitly excludes devices for large groups, which is consistent with the small group description.  
- **No Training (training = false):** The trajectory’s success under `training = true` rules out the need for devices in non-training contexts.  

This skill is provisional and applies only to the specific combination of attributes in the recorded instance. Alternative configurations may exist for different scenarios.
