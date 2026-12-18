---
name: multi-select-mr03-r20
description: |
  Skill: Device Enablement for Training with Remote Attendees and Presentation
---

### Skill: Device Enablement for Training with Remote Attendees and Presentation  
**Supported Rules:**  
[reuse skill: device-requirements-based-on-attribute-specific-triggers | when: remote_attendees = true, presentation = true, training = true, large_meeting = true | provides: attribute-triggered device configuration]

**Unresolved Alternatives:**  
- **Shared whiteboard link (f)**: Not enabled, but its necessity depends on whether training sessions require collaborative tools. The evidence does not rule it out, but the successful outcome suggests it was unnecessary here.  
- **Background music (x)**: Not enabled, and the task succeeded without it, implying it is not required for training sessions unless explicitly stated.  

**Excluded Possibilities:**  
- **Breakout groups (f)**: Not required since `breakout_groups` is false, and no devices for splitting groups were enabled.  

**Applicability:**  
This rule set applies to training sessions with remote attendees, presentations, and large groups. It does not apply to small meetings, non-training sessions, or scenarios without remote participation.  

**Trajectory Evidence:**  
- Steps 1–5 enable devices aligned with `remote_attendees`, `presentation`, `large_meeting`, and `training` attributes.  
- The final `ready()` call confirms the correct configuration (no errors).  
- Missing devices (f, x) were not required for the task’s success.
