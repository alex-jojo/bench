---
name: multi-select-mr09-r12
description: |
  Skill: Device Requirements for Small Group Meetings with Remote Attendees and Presentations, reusing large-meeting-foundational-devices for foundational infrastructure
---

### Skill: Device Requirements for Small Group Meetings with Remote Attendees and Presentations

**Supported Rules:**  
- **[reuse skill: large-meeting-foundational-devices | when: large_meeting = true | provides: main lighting and door occupancy sign]**  
- **Projector (c):** Required when a presentation is planned (`presentation = true`). Enabled in the trajectory, matching the condition.  
- **Video conferencing terminal (d):** Required when remote attendees are present (`remote_attendees = true`). Enabled in the trajectory, consistent with the condition.  

**Unresolved Alternatives:**  
- **Main lighting (a):** Enabled via the reused `large-meeting-foundational-devices` skill, which provides foundational lighting for large spaces.  
- **Door occupancy sign (b):** Enabled via the reused `large-meeting-foundational-devices` skill, ensuring visibility for large groups.  

**Excluded Possibilities:**  
- **Lectern amplification (e):** Not enabled, and the absence aligns with `training = false` and `breakout_groups = false`, which do not require audio amplification.  
- **Shared whiteboard link (f):** Not enabled, consistent with `breakout_groups = false`, which does not necessitate collaborative tools.  

**Applicability:**  
This skill applies to cases where `presentation = true`, `remote_attendees = true`, `training = false`, `large_meeting = true`, and `breakout_groups = false`. The `large-meeting-foundational-devices` skill provides foundational devices (a, b) for large meetings, while additional devices (c, d) are conditionally enabled based on specific requirements.  

**Citation:**  
Trajectory `R12` enables `b`, `c`, `d`, and `a` successfully, with `ready()` confirming the setup. The outcome (`task_success = true`) supports the inclusion of these devices under the given conditions.
