---
name: device-requirements-training-remote-breakout
description: |
  Configures room devices for training sessions with remote attendees and breakout groups, leveraging shared lighting setup
---

### Skill: Device Requirements for Training with Remote Attendees and Breakout Groups

**Purpose**  
Configures room devices for training sessions with remote attendees and breakout groups, leveraging shared lighting setup.

**When to Use**  
When `training = true`, `remote_attendees = true`, and `breakout_groups = true`.

**Inputs / Expected Context**  
- `training`: Boolean indicating if the session includes training.  
- `remote_attendees`: Boolean indicating if attendees join remotely.  
- `breakout_groups`: Boolean indicating if attendees split into smaller groups.  

**Workflow**  
1. [reuse skill: main-lighting-enabling | when: always | provides: baseline main lighting]  
2. Enable **Video conferencing terminal (d)** for `remote_attendees = true` and `training = true`.  
3. Enable **Projector (c)** for `presentation = true` and `training = true`.  
4. Enable **Shared whiteboard link (f)** for `breakout_groups = true` and `training = true`.  
5. Optionally enable **Door occupancy sign (b)** to indicate room use during training.  

**Verification**  
- Confirm `d`, `c`, and `f` are enabled.  
- Ensure `a` (Main lighting) is activated via the reused skill.  
- Avoid enabling unnecessary devices like `x` (Background music) unless explicitly required.  

**Constraints / Guardrails**  
- Cannot omit `d`, `c`, and `f` for their respective conditions.  
- `b` is optional and depends on room usage policies.  
- No device is enabled beyond the required set to prevent task failure.  

**Output**  
The on-list must include `d`, `c`, `f`, and `a` (via reuse), with no extraneous devices.
