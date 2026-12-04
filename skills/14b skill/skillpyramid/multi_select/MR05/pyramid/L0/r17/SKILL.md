---
name: multi-select-mr05-r17
description: |
  Provisional Skill for Room Setup
---

### Provisional Skill for Room Setup

**Supported Rules:**
- **Device `a` should be on** when `presentation` is true (observed in R17, where `presentation: true` and `a` was turned on).
- **Device `d` should be on** when `remote_attendees` is true (observed in R17, where `remote_attendees: true` and `d` was turned on).
- **Device `e` should be off** when `breakout_groups` is false (observed in R17, where `breakout_groups: false` and `e` was turned off).

**Applicability:**
These rules apply to the current booking attributes (`presentation: true`, `remote_attendees: true`, `large_meeting: true`, `breakout_groups: false`). The final target state (`a`, `b`, `c`, `d` on) aligns with these correlations. However, `b` and `c` remain unexplained in this instance, as their activation may depend on other attributes (e.g., `large_meeting: true`) or default settings.

**Unresolved Alternatives:**
- **Untested possibilities:** Whether `b` and `c` are always on for large meetings, or if their state depends on other attributes not present here (e.g., `training`).
- **Excluded possibilities:** No evidence suggests `e` should be on in this configuration, as `breakout_groups: false` explicitly rules out its use here.

**Citations:**
- **Inclusion:** R17 steps show `a`, `d` were activated due to `presentation` and `remote_attendees` being true; `e` was deactivated due to `breakout_groups: false`.
- **Exclusion:** `e` was off in the final state, consistent with `breakout_groups: false`.
- **Unresolved:** `b` and `c`’s activation remains unexplained by the current attributes, requiring further data to confirm their dependency.
