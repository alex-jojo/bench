---
name: device-requirements-for-training-remote-breakout
description: |
  Enables devices for training sessions with remote attendees and breakout groups
---

### Device Requirements for Training with Remote Attendees and Breakout Groups

**Purpose**  
Enable essential devices for training sessions involving remote participants and breakout groups, including a shared whiteboard link for collaboration.

**When to Use**  
For training sessions (`training = true`) with remote attendees (`remote_attendees = true`) and breakout groups (`breakout_groups = true`).

**Inputs / Expected Context**  
- `training` = true  
- `remote_attendees` = true  
- `breakout_groups` = true  
- No conflicting attributes overriding device requirements  

**Workflow**  
1. [reuse skill: shared-whiteboard-link-for-breakout-groups | when: breakout_groups = true | provides: enable device f]  
2. Enable **Video conferencing terminal (d)** for remote attendance and training.  
3. Enable **Main lighting (a)** to ensure visibility during sessions.  
4. Enable **Door occupancy sign (b)** to indicate the room is in use.  

**Verification**  
Confirm the final on-list includes `["d", "f", "a", "b"]` after calling `ready()`.  

**Constraints / Guardrails**  
- Only applies to training sessions with remote attendees and breakout groups.  
- Does not include devices for presentations (`presentation = false`).  
- Assumes no overriding requirements for lighting or occupancy signs.  

**Output**  
The room is configured with video conferencing, shared whiteboard, lighting, and occupancy sign for training with remote breakout groups.
