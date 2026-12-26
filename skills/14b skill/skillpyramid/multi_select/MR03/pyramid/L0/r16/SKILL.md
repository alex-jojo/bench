---
name: multi-select-mr03-r16
description: |
  Provisional Skill for Instance R16
---

### Provisional Skill for Instance R16

**Supported Rules Based on Observations:**
- **Training sessions with presentations require:**  
  - `a` (Main lighting)  
  - `b` (Door occupancy sign)  
  - `c` (Projector)  
  - `d` (Video conferencing terminal)  
  - `e` (Lectern amplification)  

**Applicability:**  
This applies when:  
- `training` is true  
- `presentation` is true  
- `large_meeting` is true  
- `remote_attendees` is false  
- `breakout_groups` is false  

**Unresolved Alternatives:**  
- **Untested Possibilities:**  
  - Whether `d` (Video conferencing terminal) is required for training sessions **without** remote attendees (this case enabled it despite `remote_attendees` being false).  
  - Whether `a` (Main lighting) is universally required or context-dependent (e.g., for large meetings only).  

- **Evidence-Ruled-Out Cases:**  
  - No evidence suggests `f` (Shared whiteboard link) or `x/y` (Background music, Decorative lights) are required in this configuration.  

**Citations:**  
- Trajectory R16: Enabled devices `a, b, c, d, e` for a training session with `presentation=true`, `large_meeting=true`, `remote_attendees=false`, `breakout_groups=false`.  
- Outcome: `task_success=true` with these devices.  

**Note:** This rule is provisional and derived from a single example. Alternative explanations (e.g., `d` being required for training logistics rather than remote attendees) remain unresolved.
