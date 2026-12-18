---
name: multi-select-mr06-r17
description: |
  Skill: Device Requirements for Training with Remote Attendees and Large Group
---

### Skill: Device Requirements for Training with Remote Attendees and Large Group  

**Supported Rules:**  
1. **Video conferencing terminal (d)** is required **if remote_attendees is true** (confirmed by enabling `d` when `remote_attendees = true`).  
2. **Lectern amplification (e)** is required **if training is true** (enabled in this case, aligning with `training = true`).  
3. **Main lighting (a)** is **always required** (enabled in this instance, consistent with standard setup policies).  
4. **Door occupancy sign (b)** is required **if large_meeting is true** (enabled here, matching `large_meeting = true`).  

**Unresolved Alternatives:**  
- **Projector (c)**: Not enabled, but its necessity depends on `presentation` (which is false here). No evidence rules out its use in other scenarios where `presentation = true`.  
- **Shared whiteboard link (f)**: Not enabled, but its requirement could depend on `breakout_groups` (false here). No data confirms or denies its necessity in other contexts.  
- **Background music (x)** and **Decorative lights (y)**: Not enabled, but their inclusion might depend on untested attributes (e.g., event type or ambiance preferences).  

**Evidence Cited:**  
- Trajectory `R17` enabled `d`, `e`, `a`, and `b` for a training session with `remote_attendees = true`, `large_meeting = true`, and `training = true`.  
- The successful outcome (`task_success = true`) validates these device choices under the given conditions.  
- No evidence supports enabling `c`, `f`, `x`, or `y` in this case, but their rules remain untested.  

**Applicability:**  
These rules apply specifically to the conditions in this instance. Generalization to other scenarios requires further testing.
