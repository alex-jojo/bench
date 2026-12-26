---
name: multi-select-mr06-r04
description: |
  Provisional Skill for Device Configuration with Reuse
---

### Provisional Skill for Device Configuration with Reuse

**Supported Rules (Confirmed by Observations):**  
- **`a` (Main lighting)** and **`b` (Door occupancy sign)** are required for all bookings.  
- **`d` (Video conferencing terminal)** is required when `remote_attendees` is true.  
- **`e` (Lectern amplification)** is required for `training` sessions.  

**Excluded Devices (Evidence Rules Out):**  
- **`c` (Projector)** is **not** required here. Enabling it earned 0 reward, and the task failed with extra devices.  
- **`x` (Background music)** and **`y` (Decorative lights)** are **not** required for this configuration.  

**Unresolved Alternatives (Untested Possibilities):**  
- Whether **`c`** is required for `training` sessions (this episode does not confirm or rule it out).  
- Whether **`f` (Shared whiteboard link)** is required for `training` or `remote_attendees` (not tested here).  

**Applicability:**  
This rule applies to scenarios with:  
- `training` = true,  
- `remote_attendees` = true,  
- `large_meeting` = false,  
- `presentation` = false,  
- `breakout_groups` = false.  

**Citations:**  
- Trajectory **R04** shows rewards for `a`, `b`, `d`, `e` (confirmed required).  
- Task failure in **R04** confirms that enabling `c`, `x`, `y` was incorrect.  

**Workflow:**  
1. Check if `remote_attendees` is true → delegate to [reuse skill: device-enablement-attributes | when: remote_attendees=true | provides: enable d].  
2. Check if `training` is true → delegate to [reuse skill: device-enablement-attributes | when: training=true | provides: enable e].  
3. Confirm no other devices are enabled unless explicitly required by these rules.  

**Verification:**  
- Ensure devices are enabled **only** when their corresponding attribute is true.  
- Confirm the on-list matches the exact set of enabled devices derived from the attributes.  

**Constraints / Guardrails:**  
- This skill does not handle device disablement or interactions beyond the listed rules.  
- Each device is enabled **only** when its specific attribute is true (e.g., `d` is never enabled when `remote_attendees` is false).  
- Does not address untested scenarios (e.g., `a` for small meetings, `f` for non-breakout groups).  

**Output:**  
A complete on-list of enabled device IDs (`d`, `e`) matching the attributes, ready for final confirmation.
