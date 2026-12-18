---
name: multi-select-mr05-r06
description: |
  Provisional Skill: Device Requirements for Training with Remote Attendees and Large Groups
---

### Provisional Skill: Device Requirements for Training with Remote Attendees and Large Groups

**Purpose**  
Configures device requirements for training sessions with remote attendees and large groups, leveraging foundational base devices for fundamental room setup.

**When to Use**  
When `training` is true, `remote_attendees` is true, and `large_meeting` is true.  
**Inputs / Expected Context**  
- `training` flag indicating a training session  
- `remote_attendees` flag for remote participation  
- `large_meeting` flag for large group size  

**Workflow**  
1. [reuse skill: base-devices-setup | when: always | provides: base visibility and room status]  
2. Enable **Video conferencing terminal (d)** when `remote_attendees` is true.  
3. Enable **Lectern amplification (e)** when `training` is true.  
4. Exclude **Projector (c)** when `presentation` is false.  
5. Exclude **Shared whiteboard link (f)** when `breakout_groups` is false.  

**Verification**  
Confirm the on-list includes `d`, `e`, and excludes `c`/`f` as per attribute values. Base devices `a` and `b` are ensured via the `base-devices-setup` skill.  

**Constraints / Guardrails**  
- Relies on `base-devices-setup` for mandatory base devices.  
- No overrides for `a` or `b` under any conditions.  
- Fails if `d` or `e` are missing despite attribute triggers.  

**Output**  
Room configured with video conferencing, amplification, and shared base devices for training with remote participants in a large setting.
