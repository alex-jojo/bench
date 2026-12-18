---
name: multi-select-mr07-r01
description: |
  Selects required devices for small in-person meetings with breakout groups by reusing attribute-to-device mappings
---

**Skill:**  
For small groups (large_meeting=false), in-person attendance (remote_attendees=false), regular meetings (training=false), no presentation (presentation=false), and breakout groups (breakout_groups=true), this skill delegates device selection to the attribute-to-device-mappings skill.

**Evidence:**  
- **Device f ("Shared whiteboard link")** was enabled and rewarded (reward=1), matching the need for collaboration in breakout groups.  
- **Device c ("Projector")** and **e ("Lectern amplification")** were enabled but not rewarded (reward=0), indicating they are unnecessary here due to no presentation.  
- **Device d ("Video conferencing terminal")** was not enabled, which is correct given remote_attendees=false.  

**Unresolved Alternatives:**  
- **Device a ("Main lighting")** and **b ("Door occupancy sign")** were enabled but not rewarded, suggesting they may be required by default for in-person attendance.  

**Applicability:**  
This rule applies to small, in-person meetings with breakout groups, using shared attribute-to-device mappings for device selection.

[reuse skill: attribute-to-device-mappings | when: large_meeting=false, remote_attendees=false, training=false, presentation=false, breakout_groups=true | provides: device selection based on meeting attributes]
