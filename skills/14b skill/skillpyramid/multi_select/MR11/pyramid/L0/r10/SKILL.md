---
name: multi-select-mr11-r10
description: |
  Provisional Skill for Instance R10
---

### Provisional Skill for Instance R10

**Supported Rules**  
- **Enable "Main lighting" (a)**: Required for any session, as lighting is foundational.  
- **Enable "Projector" (c)**: Required when a presentation is planned (`presentation = true`).  
- **Enable "Shared whiteboard link" (f)**: Required for breakout groups (`breakout_groups = true`) to facilitate collaboration.  
- **Enable "Door occupancy sign" (b)**: Required for training sessions (`training = true`) to signal room usage.  

**Applicability**  
These rules apply when:  
- `training = true` (training session),  
- `presentation = true` (presentation planned),  
- `breakout_groups = true` (split into smaller groups),  
- `large_meeting = false` (small group),  
- `remote_attendees = false` (in-person only).  

**Unresolved Alternatives**  
- **Untested Possibilities**:  
  - Whether "Decorative lights" (y) or "Background music" (x) are ever required for training sessions.  
  - Whether "Video conferencing terminal" (d) is excluded when `remote_attendees = false` (no remote participants).  
- **Excluded by Evidence**:  
  - "Video conferencing terminal" (d) is not required here, as `remote_attendees = false` and no reward was given for enabling it.  

**Citations**  
- Trajectory R10: Enabled `a`, `b`, `c`, `f` successfully (`task_success = true`).  
- Observations: `presentation = true`, `training = true`, `breakout_groups = true`, `large_meeting = false`, `remote_attendees = false`.  

**Note**  
This rule set is provisional and based on a single episode. Alternative explanations (e.g., "Door occupancy sign" (b) being optional for training) remain unresolved without further data.
