---
name: multi-select-mr11-r18
description: |
  Provisional Skill for Instance R18
---

### Provisional Skill for Instance R18

**Supported Rules:**
- **Device d (Video conferencing terminal)** is required when **remote_attendees** is true.  
  *Evidence*: Enabled in this episode (reward +1) and aligned with the condition that "some people will join remotely."

- **Device b (Door occupancy sign)** and **device a (Main lighting)** are enabled in this episode, but their inclusion is **not definitively tied to any single attribute** in this case.  
  *Observation*: Both were enabled when **large_meeting** was true, but this could also reflect a venue policy unrelated to group size (e.g., standard setup for all bookings). No exclusionary evidence exists for these devices in this context.

- **Device e (Lectern amplification)** is enabled here, but its inclusion is **untested** against the attributes.  
  *Unresolved*: No attribute (e.g., presentation, breakout_groups, or training) directly explains its activation in this scenario. Alternative explanations (e.g., default for large groups) remain possible.

**Excluded Possibilities:**
- **Device c (Projector)** and **device f (Shared whiteboard link)** are not enabled in this episode, but their absence is **not ruled out** by the attributes.  
  *Unresolved*: The lack of presentation or training does not necessarily exclude them (e.g., they might be optional or context-dependent).

**Unresolved Cases:**
- **Device x (Background music)** and **device y (Decorative lights)** are not addressed in this episode.  
- The role of **device e** in large meetings without presentations or breakout groups remains unclear.

**Conclusion:**  
This episode confirms **device d** is required for **remote_attendees**. Other devices (a, b, e) may be influenced by **large_meeting**, but further evidence is needed to establish definitive rules. Avoid assuming device necessity based solely on name or common expectations.
