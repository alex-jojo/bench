---
name: multi-select-mr06-r01
description: |
  Provisional Skill for Device Setup with Shared Reuse
---

### Provisional Skill for Device Setup with Shared Reuse

**Supported Rules (Based on Observations in R01):**
[reuse skill: device-enablement-attributes | when: remote_attendees/presentation/breakout_groups/large_meeting/training attributes | provides: atomic device enablement based on booking attributes]

**Unresolved Alternatives:**
- **`a` (Main lighting)** could be required for all meetings (not just large ones) or only when combined with other conditions (e.g., `presentation` or `remote_attendees`).  
- **`b` (Door occupancy sign)** might be required for any meeting, not just large ones, but the evidence here only confirms its use in large meetings.  

**Excluded Possibilities (Ruled Out by Evidence):**
- **`e` (Lectern amplification)** is not required when `training` is false (as in R01).  
- **`f` (Shared whiteboard link)** is not required when `breakout_groups` is false (as in R01).  
- **`x` (Background music)** and **`y` (Decorative lights)** are not required in this case, but their exclusion is not definitive due to limited data.  

**Applicability:**  
This skill applies to scenarios with `large_meeting`, `remote_attendees`, and `presentation` attributes. It now delegates device enablement logic to `device-enablement-attributes` for consistency with broader attribute-based rules.  

**Caveat:**  
A single example cannot confirm universal rules. For instance, `a` (Main lighting) might be required in all cases, but this is not yet verified. Alternative explanations (e.g., lighting being a default) remain possible.
