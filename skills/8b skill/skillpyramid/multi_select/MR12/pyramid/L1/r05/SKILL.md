---
name: device-requirements-for-training-with-remote-and-presentation
description: |
  Skill for enabling devices in training sessions with remote attendees and presentations, including breakout group support
---

### Skill: Device Requirements for Training Sessions with Remote Attendees and Presentations

**Purpose**  
Enable essential devices for training sessions with remote attendees, presentations, and breakout group collaboration.

**When to Use**  
- When `training` = true  
- When `remote_attendees` = true  
- When `presentation` = true  
- When `breakout_groups` = true (triggers shared whiteboard link via reuse)

**Inputs / Expected Context**  
- `training` = true  
- `remote_attendees` = true  
- `presentation` = true  
- `breakout_groups` = true (optional but triggers shared whiteboard link)  

**Workflow**  
1. [reuse skill: shared-whiteboard-link-for-breakout-groups | when: breakout_groups = true | provides: enable device f]  
2. **Enable "Video conferencing terminal" (d)** when `remote_attendees` is true.  
3. **Enable "Main lighting" (a)** always.  
4. **Enable "Projector" (c)** when `presentation` is true.  
5. **Enable "Door occupancy sign" (b)** for training sessions.  
6. **Verify** the devices `d`, `a`, `c`, `b`, and `f` (if `breakout_groups` is true) are active in the final on-list.  

**Verification**  
Confirm `d`, `a`, `c`, and `b` are included in the `on` array. If `breakout_groups` is true, confirm `f` is also included after calling `ready()`.  

**Constraints / Guardrails**  
- Only activates when `training` = true, `remote_attendees` = true, and `presentation` = true.  
- Breakout group support (`breakout_groups` = true) triggers the shared whiteboard link (f) via reuse.  
- No dependencies on other devices beyond specified rules.  

**Output**  
The required devices for training sessions with remote attendees and presentations are enabled. If breakout groups are active, the shared whiteboard link (f) is activated via reuse.
