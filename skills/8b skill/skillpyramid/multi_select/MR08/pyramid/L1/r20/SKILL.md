---
name: multi-select-mr08-r20
description: |
  Skill: Training with Breakout Groups Requires Specific Devices
---

### Skill: Training with Breakout Groups Requires Specific Devices  
**Rules:**  
- [reuse skill: video-conferencing-terminal-for-remote-attendees | when: remote_attendees = true | provides: Video Conferencing Terminal]  
- **Lectern amplification (e)** is required for training sessions.  
- **Main lighting (a)** and **door occupancy sign (b)** are always required for in-person meetings.  
- **Shared whiteboard link (f)** is required when breakout groups are planned.  

**Applicability:**  
- Applies to **training sessions** (`training = true`) with **breakout groups** (`breakout_groups = true`) and **no presentation** (`presentation = false`).  
- **Large_meeting = false** and **remote_attendees = false** in this case.  

**Unresolved Alternatives:**  
- The inclusion of **video conferencing terminal (d)** may depend on untested policies (e.g., breakout group coordination). Trajectory R20 rewards its use, but this does not establish a general rule.  
- **Shared whiteboard link (f)** is explicitly enabled, but its necessity for breakout groups is not universally confirmed.  

**Evidence:**  
- Trajectory R20 successfully enables `e`, `a`, `b`, and `f` for a training session with breakout groups.  
- The terminal `d` is enabled despite `remote_attendees = false`, suggesting it may be required for breakout group management.  
- No explicit policy contradicts these choices, but the example does not confirm `d` is always required.  

**Exclusions:**  
- **Projector (c)** and **background music (x)** are not required here, as the task does not involve multimedia or ambiance.  
- **Decorative lights (y)** are not needed for training sessions.  

This skill is specific to the observed conditions and does not generalize to all scenarios.
