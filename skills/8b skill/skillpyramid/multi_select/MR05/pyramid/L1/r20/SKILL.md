---
name: device-requirements-training-remote-breakout
description: |
  Skill for training sessions with remote attendees and breakout groups, reusing base devices setup
---

### Skill: Device Requirements for Training with Remote Attendees and Breakout Groups

**Purpose**  
Configures essential devices for training sessions involving remote attendees and breakout groups, leveraging shared base devices for lighting and room status.

**When to Use**  
Required for training sessions (`training` is true) with remote attendees (`remote_attendees` is true) and breakout groups (`breakout_groups` is true). Assumes base devices are managed by a dedicated setup skill.

**Inputs / Expected Context**  
- Training session with remote attendees and breakout groups  
- Base devices (a, b) already enabled via `base-devices-setup`  

**Workflow**  
1. [reuse skill: base-devices-setup | when: base setup required | provides: lighting and door sign]  
2. Enable **Video conferencing terminal (d)** for remote attendees.  
3. Enable **Lectern amplification (e)** for training sessions.  
4. Enable **Shared whiteboard link (f)** for breakout groups.  

**Verification**  
Confirm `d`, `e`, and `f` are enabled alongside the reused `a` and `b` devices in the on-list.  

**Constraints / Guardrails**  
- Relies on `base-devices-setup` for `a` and `b`; this skill assumes those devices are already active.  
- Only applies to training sessions with remote attendees and breakout groups.  
- Excludes projector (c) and background music (x) as confirmed by zero rewards in historical records.  

**Output**  
The room is configured with video conferencing, lectern amplification, and shared whiteboard for training, while base lighting and door sign are managed by a dedicated setup.
