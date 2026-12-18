---
name: multi-select-mr11-r14
description: |
  Provisional Skill: Device Requirements for Training Sessions with In-Person Attendees and Presentations
---

### Provisional Skill: Device Requirements for Training Sessions with In-Person Attendees and Presentations

**Supported Rules:**  
- **Projector (c)** is required when a presentation is planned (presentation = true) and the session is a training session (training = true).  
- **Main lighting (a)** is required for in-person training sessions (remote_attendees = false) and large meetings (large_meeting = true).  
- **Door occupancy sign (b)** is required for in-person attendance (remote_attendees = false) and large meetings (large_meeting = true).  

**Applicability:**  
This rule set applies to scenarios where:  
- `training = true`  
- `remote_attendees = false`  
- `presentation = true`  
- `large_meeting = false` (small group)  
- `breakout_groups = false` (group stays together).  

**Unresolved Alternatives:**  
- **Lectern amplification (e)** or **shared whiteboard link (f)** might be required for presentations, but the evidence does not confirm or rule this out. The successful outcome included only a, b, c, so these devices are not definitively excluded.  
- **Video conferencing terminal (d)** is not needed here due to `remote_attendees = false`, but its absence is not tested in this case.  

**Evidence Cited:**  
- Trajectory R14 enabled `a`, `b`, and `c` successfully, with the final `ready()` call confirming the setup.  
- The initial request explicitly states `training = true`, `presentation = true`, and `remote_attendees = false`.  
- No reward was given for enabling `d`, `e`, or `f`, but this does not conclusively rule out their necessity in other contexts.  

**Excluded Possibilities:**  
- **Background music (x)** and **decorative lights (y)** are not required for training sessions with small in-person groups.  
- **Breakout groups (breakout_groups = false)** negate the need for devices supporting split-group dynamics (e.g., multiple projectors or whiteboards).  

**Workflow:**  
1. [reuse skill: device-enablement-by-attribute | when: training = true, presentation = true, remote_attendees = false, large_meeting = false, breakout_groups = false | provides: projector (c), main lighting (a), door occupancy sign (b)]  
2. Confirm room readiness with `ready()`.  

**Verification:**  
- Confirm devices `a`, `b`, and `c` are enabled exactly when their corresponding attributes are true.  
- Ensure no extraneous devices are activated.  

**Constraints / Guardrails:**  
- Relies on `device-enablement-by-attribute` to handle attribute-specific device activation.  
- Does not handle venue-specific policies or unlisted devices.  
- Fails if attributes are undefined or conflicting.  

**Output:**  
- A list of enabled devices matching the required attribute conditions.
