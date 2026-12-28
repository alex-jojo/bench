---
name: multi-select-mr02-r17
description: |
  Provisional Skill: Device Requirements for Meeting Setup
---

### Provisional Skill: Device Requirements for Meeting Setup  
**Supported Rules:**  
- **Presentation (true)** → **Projector (c)** is required for the presentation.  
- **Remote attendees (true)** → **Video conferencing terminal (d)** is required for remote participation.  
- **Small group (large_meeting = false)** → **Main lighting (a)** and **Door occupancy sign (b)** are standard for all meetings.  

**Evidence Rules Out:**  
- **Shared whiteboard link (f)** is unnecessary, as breakout_groups is false and no whiteboard use is mentioned.  
- **Background music (x)** and **Decorative lights (y)** are not required for a regular meeting with no training.  

**Unresolved Alternatives:**  
- **Lectern amplification (e)** is not enabled, though a presentation may theoretically require it. The evidence does not confirm its necessity here.  
- **Large_meeting (false)** does not exclude the need for additional lighting or signage beyond the standard setup.  

**Applicability:**  
The trajectory confirms that devices **a, b, c, d** are enabled and sufficient for the booking. The final `ready()` call validates the on-list as correct, aligning with the policy of requiring devices based on the five attributes.  

**Trajectory ID:** R17  
**Observations:** Steps 1–4 enable devices a, b, c, d, and the final `ready()` confirms the list as valid.
