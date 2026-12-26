---
name: multi-select-mr04-r07
description: |
  Provisional Skill for Instance R07
---

### Provisional Skill for Instance R07

**Supported Rules:**
- **Enable `d` (Video conferencing terminal)** when `remote_attendees` is true (observed in steps and reward for enabling `d`).
- **Enable `c` (Projector)** when `presentation` is true (reward for enabling `c` confirms this).
- **Enable `e` (Lectern amplification)** when `training` is true (reward for enabling `e` confirms this).
- **Enable `a` (Main lighting) and `b` (Door occupancy sign)** when `large_meeting` is true (rewards for `a` and `b` confirm this).

**Unresolved Alternatives:**
- **`y` (Decorative lights)** was enabled but earned 0 reward, suggesting it is **not required** in this case. However, the evidence does not rule out scenarios where decorative lighting might be required for aesthetic purposes unrelated to the attributes.
- **`x` (Background music)** and **`f` (Shared whiteboard link)** were not enabled, but the evidence does not confirm whether they are required or excluded for this configuration.

**Excluded Possibilities:**
- **`y` (Decorative lights)** is **not required** when `large_meeting` is true and no explicit request for ambiance is made (evidence from 0 reward and task failure).
- **Breakout groups** (`breakout_groups` = false) do not trigger any device requirements (no reward for devices tied to group splitting).

**Applicability:**
This rule applies to bookings with `training = true`, `presentation = true`, `remote_attendees = true`, and `large_meeting = true`. It does not address cases where `breakout_groups` is true or where `shared_whiteboard` might be needed. 

**Citations:**
- Reward for `d` (step 1), `c` (step 5), `e` (step 6), `a` (step 3), `b` (step 4) confirms inclusion.
- 0 reward for `y` (step 2) and task failure suggest exclusion.
