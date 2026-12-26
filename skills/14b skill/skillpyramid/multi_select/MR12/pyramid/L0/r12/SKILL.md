---
name: multi-select-mr12-r12
description: |
  Provisional Skill for Instance R12
---

### Provisional Skill for Instance R12

**Supported Rules (Established by Observations):**
- **Device d (Video conferencing terminal)** is required when `remote_attendees` is true.  
  *Evidence:* Enabled in R12 (reward +1) for remote attendees.  
- **Device a (Main lighting)** is likely required for `large_meeting`.  
  *Evidence:* Enabled in R12 (reward +1) for a large group.  
- **Device b (Door occupancy sign)** is likely required for `large_meeting`.  
  *Evidence:* Enabled in R12 (reward +1) for a large group.  
- **Device f (Shared whiteboard link)** is likely required when `breakout_groups` is true.  
  *Evidence:* Enabled in R12 (reward +1) for breakout groups.  

**Unresolved Alternatives:**  
- The policy may require combinations of attributes (e.g., `remote_attendees` + `breakout_groups` for device d/f).  
- Other attributes (e.g., `presentation`, `training`) were false in this case, so their exclusion is untested.  

**Excluded Possibilities (Ruled Out by Evidence):**  
- No evidence supports device x/y (background music, decorative lights) being required in this configuration.  
- No evidence supports device c (projector) or e (lectern amplification) being required here.  

**Applicability:**  
This skill applies to scenarios with `large_meeting = true`, `remote_attendees = true`, `breakout_groups = true`, and `presentation = false`, `training = false`.  

**Caveat:**  
A single example cannot confirm these as universal rules. Further testing is needed to validate exclusions (e.g., whether `presentation = true` would require device c).
