---
name: device-requirements-for-training-with-remote-attendees-presentation
description: |
  Skill to determine device requirements for training sessions with remote attendees and presentations, including breakout group support
---

### Skill: Device Requirements for Training with Remote Attendees and Presentation  
**Rules:**  
- **Main lighting (a)** is always required.  
- **Video conferencing terminal (d)** is required if `remote_attendees` is true.  
- **Projector (c)** is required if `presentation` is true.  
- **Lectern amplification (e)** is required if `training` is true.  
- [reuse skill: shared-whiteboard-link-for-breakout-groups | when: breakout_groups = true | provides: shared whiteboard link (f)]  

**Applicability:**  
For a training session (`training = true`) with remote attendees (`remote_attendees = true`), a presentation (`presentation = true`), and breakout groups (`breakout_groups = true`), the required devices are **a, c, d, e, f**.  

**Unresolved Cases:**  
- The failure in the trajectory (task_success = false) may indicate an untested possibility that **door occupancy sign (b)** or **shared whiteboard link (f)** is required for large meetings (`large_meeting = true`). However, the evidence does not confirm this, as the initial request did not explicitly mention such needs.  
- The policy may require additional devices not directly tied to the listed attributes, but this remains unverified.  

**Citations:**  
- Trajectory R11: Enabled **a, c, d, e** (reward = 1 for each valid step), but task failed, suggesting missing/extra devices.  
- Attributes: `training = true`, `remote_attendees = true`, `presentation = true`, `large_meeting = true`.  

**Note:** This skill is provisional and does not establish an absolute rule. Alternative explanations (e.g., missing device **b** or **f**) remain possible but unsupported by the given evidence.
