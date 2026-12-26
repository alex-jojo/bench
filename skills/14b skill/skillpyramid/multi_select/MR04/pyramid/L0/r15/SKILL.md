---
name: multi-select-mr04-r15
description: |
  Provisional Skill for Instance R15
---

### Provisional Skill for Instance R15

**Supported Rules (Established by Observations):**
- **Video conferencing terminal (d)** is required when `remote_attendees = true` (observed in this case).
- **Projector (c)** and **lectern amplification (e)** are required when `presentation = true` (observed here).
- **Shared whiteboard link (f)** is required when `breakout_groups = true` (observed here).
- **Main lighting (a)** and **door occupancy sign (b)** are enabled for `large_meeting = true` (observed here).

**Unresolved Alternatives:**
- It is unclear whether `large_meeting = true` *necessitates* lighting (a) and occupancy signs (b), or if these were part of a default "all devices on" policy for large groups. This case does not test scenarios where `large_meeting = false` with other attributes.
- The role of **shared whiteboard link (f)** in breakout groups is inferred but not explicitly validated by the policy (could be a default for collaborative tools).

**Excluded Possibilities:**
- Devices **x** (background music) and **y** (decorative lights) are not required in this configuration, as they were never enabled in the successful trajectory.

**Caveats:**
- This instance does not test whether `training = true` would override or modify these rules.
- A single episode cannot confirm whether these devices are *always* required for the observed attributes or if other combinations (e.g., `remote_attendees = false` with `presentation = true`) would omit some devices.
