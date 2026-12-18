---
name: device-requirements-training-large-group
description: |
  Manages device setup for training sessions with large groups and breakout groups by reusing base devices
---

### Skill: Device Requirements for Training with Large Group and Breakout Groups  
**Purpose**  
Handles device configuration for training sessions involving large groups and breakout groups, leveraging shared base devices and adding session-specific equipment.

**When to Use**  
When training = true, large_meeting = true, and breakout_groups = true. Applies to in-person training sessions with physical breakout spaces.

**Inputs / Expected Context**  
- Training session confirmed (training = true)  
- Large physical group (large_meeting = true)  
- Breakout group activity planned (breakout_groups = true)  
- No remote attendees (remote_attendees = false)  

**Workflow**  
1. [reuse skill: base-devices-setup | when: large_meeting = true | provides: base room visibility and status]  
2. Enable **Lectern amplification (e)** for training sessions (training = true)  
3. Verify all required devices are active before proceeding  

**Verification**  
Confirm **Main lighting (a)** and **Door occupancy sign (b)** are enabled via the **base-devices-setup** skill, and **Lectern amplification (e)** is active in the on-list.

**Constraints / Guardrails**  
- Cannot override the always-required nature of main lighting (a) and door occupancy sign (b) as managed by **base-devices-setup**  
- Only applicable when training = true and large_meeting = true  
- Breakout groups (breakout_groups = true) require additional space management beyond this skill

**Output**  
The room is equipped with **Main lighting (a)** and **Door occupancy sign (b)** via **base-devices-setup**, ensuring basic functionality and accessibility, with **Lectern amplification (e)** activated for training sessions.
