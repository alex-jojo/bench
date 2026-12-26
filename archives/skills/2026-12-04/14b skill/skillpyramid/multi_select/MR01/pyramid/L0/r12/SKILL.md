---
name: multi-select-mr01-r12
description: |
  Provisional Skill for Room Setup
---

### Provisional Skill for Room Setup

**Supported Rule:**  
When a booking includes both `training: true` and `presentation: true`, the required devices are **a, b, c, e** (all on), and **f, y** (all off). This is inferred from the successful task **R12**, where the final on-list after adjustments was `["a", "b", "c", "e"]` under these conditions.

**Applicability:**  
This rule applies to scenarios where a training session includes a presentation (`training ∧ presentation`). The attributes `remote_attendees: false`, `large_meeting: false`, and `breakout_groups: false` in R12 suggest no need for additional devices (e.g., video conferencing, extra screens, or mics for groups). However, the rule is tied specifically to the combination of `training` and `presentation`, not the other attributes.

**Unresolved Alternatives:**  
- **Untested Possibility:** Could `training: true` alone (without `presentation: true`) require a subset of these devices (e.g., only `b` and `e`)?  
- **Excluded Possibility:** The evidence rules out `f` and `y` being required when `training` and `presentation` are both true, as they were explicitly turned off in R12.  

**Caveat:**  
A single example (R12) cannot establish an "always" rule. Future tasks must confirm whether this device configuration consistently applies to all `training ∧ presentation` bookings, or if other attributes (e.g., `remote_attendees`) might modify the required state.
