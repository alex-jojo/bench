---
name: multi-select-mr01-r12
description: |
  Provisional Skill for Instance R12
---

### Provisional Skill for Instance R12

**Supported Rules:**
- **Device `a` (Main lighting)** is **always required** regardless of attributes (rewarded in step 4).
- **Device `b` (Door occupancy sign)** is **required when `large_meeting` is true** (rewarded in step 1).
- **Device `e` (Lectern amplification)** is **required when `breakout_groups` is true** (rewarded in step 5).

**Excluded Candidates:**
- **Device `c` (Projector)** and **`y` (Decorative lights)** are **not required** in this scenario (no reward for enabling them, and their inclusion likely caused failure).

**Unresolved Alternatives:**
- The policy may require additional devices for `large_meeting` or `breakout_groups` beyond `a`, `b`, and `e`. However, this episode does not confirm or rule out other combinations (e.g., `f` for breakout groups).

**Citations:**
- Reward for `a` (step 4), `b` (step 1), and `e` (step 5) confirms their necessity.
- Final `task_success = false` suggests excess devices (`c`, `y`) or missing requirements not tested here.
