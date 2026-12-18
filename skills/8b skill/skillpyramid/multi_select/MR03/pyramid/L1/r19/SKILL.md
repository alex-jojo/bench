---
name: multi-select-mr03-r19
description: |
  Skill: Device Requirements for Training with Remote Attendees and Large Group
---

### Skill: Device Requirements for Training with Remote Attendees and Large Group

**Supported Rules**  
For a training session (`training = true`) with remote attendees (`remote_attendees = true`) and a large group (`large_meeting = true`), the required devices are determined by attribute-specific triggers.  

**Excluded Devices**  
- **Projector (`c`)**: Not required here, as no presentation is planned (`presentation = false`). The reward of `0` for enabling `c` confirms this.  
- **Main lighting (`a`)**: Unnecessary, as the task success was marked as false, indicating extra devices (like `a`, `b`, or `x`) were included.  
- **Door occupancy sign (`b`)** and **Background music (`x`)**: Not tied to the given attributes and were not rewarded, suggesting they are not required in this context.  

**Unresolved Alternatives**  
- **Shared whiteboard link (`f`)**: Not enabled or mentioned, but could be relevant for collaborative training. However, the evidence does not confirm or rule it out.  
- **Decorative lights (`y`)**: Not addressed in the trajectory, and their necessity depends on unspecified preferences.  

**Evidence Cited**  
- Trajectory `R19` shows `d` and `e` were enabled with rewards, while `c`, `a`, `b`, and `x` were either unrewarded or led to failure.  
- The final `ready()` call included unnecessary devices, confirming that `c`, `a`, `b`, and `x` are not required under these conditions.  

**Applicability**  
This rule applies only to training sessions with remote attendees and large groups. Other scenarios (e.g., small groups, no remote attendance) may require different devices.

[reuse skill: device-requirements-based-on-attribute-specific-triggers | when: training = true, remote_attendees = true, large_meeting = true | provides: conditional device setup based on meeting attributes]
