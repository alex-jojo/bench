---
name: device-requirements-for-small-group-meetings
description: |
  Skill for configuring devices in small group meetings with remote attendees and presentations
---

### Skill: Device Requirements for Small Group Meetings

**Supported Rules**  
- **Video conferencing terminal (d)** is required when `remote_attendees` is true, delegated to [reuse skill: video-conferencing-terminal-for-remote-attendees | when: remote_attendees = true | provides: video conferencing terminal]  
- **Projector (c)** is required when `presentation` is true.  

**Applicability**  
- For a small group (`large_meeting` false) with remote attendees (`remote_attendees` true) and a presentation (`presentation` true), the devices **d** (via reusable skill) and **c** are explicitly required by the attributes.  
- **Main lighting (a)** and **door occupancy sign (b)** are enabled by default for ambient room setup but are not directly tied to any of the five attributes. Their inclusion is an **untested possibility** in this context.  

**Unresolved Cases**  
- The trajectory includes **a** and **b**, but the policy does not specify their dependency on the attributes. While the outcome confirms their inclusion as part of the successful setup, their necessity remains unproven.  
- **Background music (x)** and **decorative lights (y)** are not referenced in the trajectory and are not required by the given attributes.  

**Evidence**  
- Trajectory confirms `d` (video conferencing terminal) and `c` (projector) were enabled and confirmed as required.  
- **a** (main lighting) and **b** (door occupancy sign) were enabled but not explicitly required by the attributes, leaving their inclusion as an unresolved alternative.  

**Conclusion**  
The skill confirms **d** (via reusable video conferencing terminal skill) and **c** as required for the specified conditions. **a** and **b** are included in the trajectory but are not directly mandated by the attributes, leaving their necessity as an untested possibility.
