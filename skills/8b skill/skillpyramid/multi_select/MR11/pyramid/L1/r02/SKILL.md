---
name: multi-select-mr11-r02
description: |
  Provisional Skill: Device Requirements Based on Attributes with Reuse
---

### Provisional Skill: Device Requirements Based on Attributes with Reuse

**Supported Rules:**
- **Projector (c)** and **Video conferencing terminal (d)** are required when **presentation** and **remote_attendees** are true, respectively. These rules are delegated to the `device-enablement-by-attribute` skill for consistent enforcement.

**Applicability:**
- This skill reuses the `device-enablement-by-attribute` skill for core device activation logic, ensuring alignment with the shared atomic operation of attribute-based device enablement.

**Unresolved Alternatives:**
- **Main lighting (a)** and **Door occupancy sign (b)** were enabled but their requirements are not explicitly tied to the attributes. While **large_meeting** (true) might justify lighting, the policy does not confirm this. Similarly, the sign could relate to **remote_attendees** or **large_meeting**, but this remains untested.
- **Lectern amplification (e)** was enabled, possibly due to the **presentation** (true), but this is not definitively established. Alternative explanations (e.g., group size or other factors) are not ruled out.

**Evidence Cited:**
- Trajectory R02: Enabled `c` (presentation), `d` (remote_attendees), and others. Task success confirms these devices as required in this context.
- Policy: Devices are evaluated based on attributes, but no explicit rules link `a`, `b`, or `e` to the given attributes. Alternative explanations remain plausible.

[reuse skill: device-enablement-by-attribute | when: presentation = true or remote_attendees = true | provides: projector (c), video conferencing terminal (d)]
