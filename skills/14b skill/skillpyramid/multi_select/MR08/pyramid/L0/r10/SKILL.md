---
name: multi-select-mr08-r10
description: |
  Provisional Skill for Device Configuration
---

### Provisional Skill for Device Configuration

**Supported Rules:**  
- **Main lighting (a)** is required when `large_meeting` is true (trajectory R10, step 1).  
- **Projector (c)** is required when `presentation` is true (trajectory R10, step 2).  
- **Door occupancy sign (b)** is required for large in-person groups (`large_meeting` true, `remote_attendees` false) (trajectory R10, step 3).  
- **Lectern amplification (e)** is required for meetings with presentations (`presentation` true) (trajectory R10, step 4).  

**Applicability:**  
This configuration applies to scenarios where:  
- `large_meeting` = true  
- `presentation` = true  
- `remote_attendees` = false  
- `breakout_groups` = false  
- `training` = false  

**Unresolved Alternatives:**  
- **Exclusion of decorative lights (y)** or **background music (x)** is confirmed here, but no evidence rules out their use in other contexts.  
- **Shared whiteboard link (f)** was not enabled here, but its necessity for large meetings with presentations remains untested.  
- **Video conferencing terminal (d)** is explicitly excluded when `remote_attendees` = false, but this case does not test its inclusion in hybrid scenarios.  

**Caveat:**  
A single example cannot establish universal rules. For instance, `door occupancy sign (b)` might be optional in smaller meetings, but this case does not test that. Always verify against additional episodes for confirmation.
