---
name: multi-select-mr03-r04
description: |
  Provisional Skill for Training Sessions with Breakout Groups
---

### Provisional Skill for Training Sessions with Breakout Groups

**Supported Rules:**  
- **When `training = true`, `large_meeting = true`, and `breakout_groups = true`, the required devices are:**
  - `a` (Main lighting)
  - `b` (Door occupancy sign)
  - `d` (Video conferencing terminal)
  - `e` (Lectern amplification)
  - `f` (Shared whiteboard link)  

**Applicability:**  
This configuration was confirmed in trajectory **R04** (task_success: true). The enabled devices matched the conditions: a large in-person training session with breakout groups. The whiteboard link (`f`) likely supports breakout collaboration, while the video conferencing terminal (`d`) may be used for remote breakout coordination (even though `remote_attendees = false` here). The door occupancy sign (`b`) and main lighting (`a`) are standard for large groups.

**Unresolved Alternatives:**  
- **Untested Possibility:** The video conferencing terminal (`d`) might not be required if `remote_attendees = false` (but it was enabled here).  
- **Excluded Possibility:** Devices like `x` (Background music) or `y` (Decorative lights) were not enabled, but this does not rule out their use in other scenarios.  

**Caveats:**  
A single example cannot establish universal rules. For instance, `d` (video conferencing) might be optional in some training setups. Always verify against the policy and reference material.  

**Trajectory Evidence:**  
- **R04** confirmed success with devices `a, b, d, e, f` under conditions: `training = true`, `large_meeting = true`, `breakout_groups = true`.
