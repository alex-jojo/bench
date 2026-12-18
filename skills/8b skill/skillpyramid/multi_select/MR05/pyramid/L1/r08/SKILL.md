---
name: device-requirements-training-remote-presentation
description: |
  Configures devices for training sessions with remote attendees and presentations, reusing foundational room setup capabilities
---

### Skill: Device Requirements for Training with Remote Attendees and Presentation

**Purpose**  
Configures devices for training sessions with remote attendees and presentations, reusing foundational room setup capabilities.

**When to Use**  
For training sessions (`training` is true) with remote attendees (`remote_attendees` is true) and a presentation (`presentation` is true). Breakout groups (`breakout_groups` is false) do not affect requirements.

**Inputs / Expected Context**  
- `training` is true  
- `remote_attendees` is true  
- `presentation` is true  
- `large_meeting` is false  

**Workflow**  
1. [reuse skill: base-devices-setup | when: room setup | provides: basic visibility and occupancy indication]  
2. Enable **Video Conferencing Terminal (d)** when `remote_attendees` is true.  
3. Enable **Lectern Amplification (e)** when `presentation` is true.  
4. Enable **Projector (c)** when `presentation` is true.  

**Verification**  
Confirm:  
- **Main lighting (a)** and **Door occupancy sign (b)** are enabled via the `base-devices-setup` skill.  
- **Video Conferencing Terminal (d)**, **Lectern Amplification (e)**, and **Projector (c)** are enabled based on their respective conditions.  

**Constraints / Guardrails**  
- Cannot override the always-required **Main lighting (a)** and **Door occupancy sign (b)** from the `base-devices-setup` skill.  
- Only enables **Video Conferencing Terminal (d)**, **Lectern Amplification (e)**, and **Projector (c)** when their conditions are explicitly met.  

**Output**  
The room is configured with:  
- Basic setup (a, b) via `base-devices-setup`  
- Remote access (d)  
- Presentation tools (e, c)
