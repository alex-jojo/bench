---
name: multi-select-mr12-r16
description: |
  Provisional Skill for Instance R16
---

### Provisional Skill for Instance R16

**Supported Rules:**
- **Video conferencing terminal (d)** is required when `remote_attendees` is true (observed in this case, reward +1 for enabling `d`).
- **Shared whiteboard link (f)** is required when `breakout_groups` is true (enabled in this case, reward +1 for enabling `f`).
- **Main lighting (a)** and **door occupancy sign (b)** are required regardless of attributes (enabled in this case, rewards +1 for both).

**Applicability:**
- This configuration applies to **training sessions** with **remote attendees** and **breakout groups**, but not to meetings with presentations or large groups (attributes not tested here).

**Unresolved Alternatives:**
- The evidence does not rule out other combinations (e.g., `c` [Projector] or `e` [Lectern amplification] might be required in untested scenarios).
- The role of `a` and `b` as always-on devices is inferred from this case but not universally confirmed.

**Cited Observations:**
- Trajectory R16 successfully enabled `d`, `f`, `a`, and `b` under conditions: `training=true`, `remote_attendees=true`, `breakout_groups=true`, `presentation=false`, `large_meeting=false`.
- Task success confirms these devices were required for the given attributes.
