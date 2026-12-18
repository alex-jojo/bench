---
name: multi-select-mr06-r05
description: |
  Provisional Skill: Device Requirements for Large Meetings with Remote Attendees and Breakout Groups
---

### Provisional Skill: Device Requirements for Large Meetings with Remote Attendees and Breakout Groups

**Supported Rules:**  
- **Main lighting (a):** Always required for large meetings.  
- **Video conferencing terminal (d):** Required when remote attendees are present.  
- **Shared whiteboard link (f):** Required for breakout groups.  
- **Door occupancy sign (b):** Required for large meetings (untested possibility, but included in the successful setup).  

**Applicability:**  
This rule set applies to scenarios where:  
- `large_meeting = true`,  
- `remote_attendees = true`,  
- `breakout_groups = true`,  
- `training = false`,  
- `presentation = false`.  

**Unresolved Alternatives:**  
- The inclusion of **door occupancy sign (b)** is not explicitly tied to any attribute in the policy. While the trajectory confirms its necessity for this instance, alternative explanations (e.g., venue policy for large groups) remain untested.  
- **Background music (x)** and **decorative lights (y)** were not enabled, but their exclusion does not contradict the evidence.  

**Evidence Cited:**  
- Trajectory `R05` enabled devices `a`, `d`, `f`, and `b`, leading to a successful outcome (`task_success = true`).  
- The reward system validated each step (rewards = 1 for required devices).  
- The policy’s fixed setup rules align with the enabled devices for the given attributes.  

**Excluded Possibilities:**  
- **Lectern amplification (e)** and **projector (c)** were not required, as the setup did not necessitate audio amplification or a projector for breakout groups.  
- **Training sessions (training = false)** did not trigger additional device requirements.  

This skill is context-specific to the observed conditions and does not generalize to all scenarios.
