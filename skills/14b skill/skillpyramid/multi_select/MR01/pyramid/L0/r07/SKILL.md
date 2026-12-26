---
name: multi-select-mr01-r07
description: |
  Provisional Skill for Device Setup
---

### Provisional Skill for Device Setup

**Supported Rules (Established by Observations):**  
- **When `presentation = true`, `remote_attendees = true`, `large_meeting = true`, and `breakout_groups = true`, enable devices `c` (Projector), `d` (Video conferencing terminal), `e` (Lectern amplification), `f` (Shared whiteboard link), `a` (Main lighting), and `b` (Door occupancy sign).**  
  *Evidence:* Trajectory **R07** successfully enabled these devices under the described conditions and achieved `task_success = true`.

**Unresolved Alternatives:**  
- **Untested possibilities:** The policy allows for device requirements based on up to two attributes. For example, `a` (Main lighting) might be required only for `large_meeting = true`, while `b` (Door occupancy sign) might be optional in smaller meetings.  
- **Excluded cases:** No evidence supports that `training = true` or `breakout_groups = false` would exclude any of these devices.  

**Constraints:**  
- This rule applies only to the specific combination of attributes in **R07**. Other scenarios (e.g., `training = true` or `remote_attendees = false`) may require different configurations.  
- **No device is labeled as "always required" or "never required"** based on this single example.  

**Citations:**  
- Trajectory **R07** confirms the inclusion of `a`, `b`, `c`, `d`, `e`, `f` under the given conditions.  
- No contradictory evidence exists in this episode.
