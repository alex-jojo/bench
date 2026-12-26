---
name: multi-select-mr03-r20
description: |
  Provisional Skill for Instance R20
---

### Provisional Skill for Instance R20

**Supported Rules:**
- **Device d (Video conferencing terminal)** is required when **remote_attendees = true** (confirmed by successful enable in this episode).
- **Device c (Projector)** and **device e (Lectern amplification)** are required when **presentation = true** (both enabled here, aligned with the request for a presentation).
- **Device b (Door occupancy sign)** is required when **large_meeting = true** (enabled here, as the group is described as large).

**Unresolved Cases:**
- **Device a (Main lighting)** was enabled in this episode but no attribute (presentation, remote_attendees, training, large_meeting, breakout_groups) directly links to its activation. This may be a default requirement or tied to an untested condition (e.g., always-on policy).

**Excluded Possibilities:**
- **Breakout_groups = false** does not rule out any device requirements here (no devices were disabled due to this attribute).
- **Training = true** did not independently trigger any device in this case (e.g., no device specific to training was enabled beyond presentation-related devices).

**Observations:**
- The successful final on-list included devices **a, b, c, d, e**. These align with the attributes **presentation = true**, **remote_attendees = true**, **large_meeting = true**, but **training = true** and **breakout_groups = false** did not directly influence device selection in this instance.
- A single example cannot establish always/never rules (e.g., device a may be required in other contexts unrelated to the attributes listed here).
