---
name: multi-select-mr08-r11
description: |
  Provisional Skill for Instance R11
---

### Provisional Skill for Instance R11

**Supported Rules:**
- **Shared whiteboard link (f)** is required when **breakout_groups** is true (observed in this episode: reward=1 for enabling `f`).
- **Door occupancy sign (b)** is required when **remote_attendees** is false (observed in this episode: reward=1 for enabling `b`).
- **Main lighting (a)** is always required (observed in this episode: reward=1 for enabling `a`).

**Excluded Possibilities:**
- **Video conferencing terminal (d)**, **lectern amplification (e)**, and **background music (x)** are not required when **remote_attendees** is false, **presentation** is false, and **training** is false (observed in this episode: reward=0 for enabling `d`, `e`, and `x`).

**Unresolved Alternatives:**
- The policy does not clarify if **main lighting (a)** is universally required or context-dependent (e.g., only for large meetings). This episode does not confirm or refute this.
- The role of **door occupancy sign (b)** in small groups is not explicitly tied to **large_meeting** status in this case, leaving room for alternative interpretations.

**Citations:**
- Trajectory R11: Enabled `f` (reward=1), `b` (reward=1), `a` (reward=1) for breakout_groups=true, remote_attendees=false. Extra devices (`d`, `e`, `x`) caused task failure despite individual rewards of 0.
- Outcome: Task failed due to inclusion of unnecessary devices (`d`, `e`, `x`), confirming their exclusion.
