---
name: multi-select-mr12-r17
description: |
  Provisional Skill for Instance R17
---

### Provisional Skill for Instance R17

**Supported Rules:**
- **Main lighting (a)** is always required (rewarded in step 3).
- **Door occupancy sign (b)** is required for `large_meeting = true` (rewarded in step 1).
- **Projector (c)** is required for `presentation = true` (rewarded in step 4).
- **Lectern amplification (e)** is required for `presentation = true` (not enabled in this episode, leading to failure).
- **Shared whiteboard link (f)** is not required for `breakout_groups = true` (enabled but unrewarded in step 5).

**Unresolved Alternatives:**
- **Decorative lights (y)** may be optional or context-dependent (enabled but unrewarded in step 2).
- **Video conferencing terminal (d)** is excluded due to `remote_attendees = false`, but this is untested in this case.

**Excluded Possibilities:**
- **Shared whiteboard link (f)** is not required for `breakout_groups = true` (evidence from unrewarded enable in step 5).
- **Decorative lights (y)** are not required for any tested attribute (evidence from unrewarded enable in step 2).

**Evidence Cited:**
- Rewards for `a`, `b`, and `c` confirm their necessity.
- Failure in this episode suggests missing `e` (lectern amplification) for `presentation = true`.
- Unrewarded enables for `f` and `y` indicate they are not required here.
