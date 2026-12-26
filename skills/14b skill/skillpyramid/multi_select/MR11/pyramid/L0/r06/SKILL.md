---
name: multi-select-mr11-r06
description: |
  Provisional Skill for Device Configuration
---

### Provisional Skill for Device Configuration

**Supported Rules Based on Observations (Trajectory R06):**  
- **`remote_attendees = true` → Enable `d` (Video conferencing terminal)**: Confirmed by reward on enabling `d` in this case.  
- **`breakout_groups = true` → Enable `f` (Shared whiteboard link)**: Confirmed by reward on enabling `f`.  

**Unresolved Cases (Evidence-Neutral Possibilities):**  
- **`large_meeting = true` → Devices `a` (Main lighting) and `b` (Door occupancy sign)**: Enabled in this case, but no evidence directly links these to `large_meeting`. Alternative explanations (e.g., default settings or unrelated attributes) remain plausible.  
- **`presentation = false` or `training = false`**: No devices were disabled or excluded in this case, so no conclusions about their impact.  

**Excluded Possibilities (Evidence Rules Out):**  
- **`presentation = true` or `training = true`**: Not applicable here, as these attributes were false, and no devices were excluded based on their absence.  

**Notes:**  
- This example does not confirm or deny whether `a` or `b` are required by `large_meeting` alone. Other scenarios would be needed to test this.  
- The policy explicitly warns against assuming device requirements based on names (e.g., "main lighting" for `a`).  

**Actionable Guidance:**  
For future tasks with `remote_attendees = true` and `breakout_groups = true`, enable `d` and `f`. For `large_meeting = true`, include `a` and `b` unless further evidence contradicts this.
