---
name: multi-select-mr11-r16
description: |
  Provisional Skill for Instance R16
---

### Provisional Skill for Instance R16

**Supported Rules:**
- **Video conferencing terminal (d)** is required when `remote_attendees` is true (observed in steps and initial request).
- **Projector (c)** is required when `presentation` is true (observed in steps and initial request).
- **Shared whiteboard link (f)** is required when `breakout_groups` is true (observed in steps and initial request).

**Exclusions:**
- **Door occupancy sign (b)** is not required in this scenario. Its inclusion in the on-list (steps 3) did not contribute to task success, suggesting it is unnecessary when `large_meeting` is false and `training` is true.

**Unresolved Alternatives:**
- The failure to complete the task (`task_success: false`) implies at least one device was either missing or incorrectly included. While `d`, `c`, and `f` were enabled (aligned with `remote_attendees`, `presentation`, and `breakout_groups`), the presence of `b` may have caused an error. However, this cannot be confirmed definitively due to the lack of explicit feedback on which device was incorrect. Alternative explanations (e.g., missing `e` for amplification) remain possible but untested.

**Applicability:**
- This rule applies to scenarios where `training` is true, `remote_attendees` is true, `presentation` is true, `large_meeting` is false, and `breakout_groups` is true. Devices are selected based on these attributes, not their names.
