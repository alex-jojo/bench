---
name: multi-select-mr11-r16
description: |
  Enables devices for training sessions with remote attendees, presentations, and breakout groups using a reusable attribute-based system
---

**Skill:**  
For a training session (`training = true`) with remote attendees (`remote_attendees = true`), a presentation (`presentation = true`), and breakout groups (`breakout_groups = true`), the required devices are managed through a reusable attribute-based system.  

**Evidence:**  
- The trajectory enabled `d`, `f`, `b`, and `c`, but the task failed due to missing `e` (lectern amplification).  
- The policy confirms `e` is essential for presentations, while `b` is not required for training sessions.  

**Unresolved Alternative:**  
The door occupancy sign (`b`) might be required for large meetings, but this task involves training, not large meetings.  

**Citation:**  
Trajectory `R16` steps (enabled `d`, `f`, `b`, `c`), outcome `task_success = false`, and the explicit mention of a presentation (`presentation = true`).  

**Workflow:**  
1. [reuse skill: device-enablement-by-attribute | when: training = true and remote_attendees = true and presentation = true and breakout_groups = true | provides: automated device activation]  
2. Confirm devices are enabled based on the attribute-based policy.  

**Verification:**  
- Ensure `e` (lectern amplification) is enabled for presentations.  
- Confirm `b` (door occupancy sign) is not enabled for training sessions.  

**Constraints / Guardrails:**  
- Relies on the `device-enablement-by-attribute` skill's attribute-to-device mapping.  
- Fails if attributes are undefined or conflicting.  
- Does not handle venue-specific policies or unlisted devices.
