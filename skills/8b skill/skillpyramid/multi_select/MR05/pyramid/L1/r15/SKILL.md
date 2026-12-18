---
name: multi-select-mr05-r15
description: |
  Device requirements for training with remote attendees, reusing base devices
---

### Skill: Device Requirements for Training with Remote Attendees

**Purpose**  
Configures devices for training sessions with remote attendees, building on foundational base devices.

**When to Use**  
When `training = true`, `remote_attendees = true`, and other attributes are false.

**Inputs / Expected Context**  
- `training = true`  
- `remote_attendees = true`  
- `presentation = false`  
- `large_meeting = false`  
- `breakout_groups = false`  

**Workflow**  
1. [reuse skill: base-devices-setup | when: training = true | provides: Main lighting (a), Door occupancy sign (b)]  
2. Enable **d (Video conferencing terminal)** for remote attendees.  
3. Enable **e (Lectern amplification)** for training sessions.  

**Verification**  
Confirm the on-list includes devices from the reused skill (a, b), d, and e before calling `ready()`.  

**Constraints / Guardrails**  
- Relies on `base-devices-setup` for foundational devices.  
- Requires **d** for remote attendance and **e** for training audio support.  
- No support for `presentation`, `large_meeting`, or `breakout_groups` in this configuration.  

**Output**  
The room is equipped with foundational devices (a, b), video conferencing (d), and lectern amplification (e), configured for training with remote attendees.
