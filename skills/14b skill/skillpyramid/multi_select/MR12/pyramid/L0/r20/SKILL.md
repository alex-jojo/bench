---
name: multi-select-mr12-r20
description: |
  Provisional Skill for Room Setup
---

### Provisional Skill for Room Setup

**Supported Rules (Based on Trajectory R20):**
- **Device `a`** should be **on** when **presentation** is true (confirmed by turning it on during this episode).
- **Device `c`** should be **on** when **training** is true (confirmed by enabling it here).
- **Devices `b` and `d`** should be **on** when **remote_attendees** is true (they were already on initially and not altered, aligning with remote attendance).
- **Devices `f`, `x`, and `y`** should be **off** when **breakout_groups** is true (explicitly turned off in this case).

**Applicability:**
- These rules apply to the current booking attributes: `presentation=true`, `remote_attendees=true`, `training=true`, `breakout_groups=true`, and `large_meeting=false`.
- The setup prioritizes devices for presentations, training, and remote connectivity while disabling non-essential devices during breakout sessions.

**Unresolved Cases:**
- **Alternative explanations**: The initial state included `f`, `x`, and `y` as on, but they were turned off here. This could indicate a dependency on `breakout_groups=true`, but other attributes (e.g., `large_meeting`) were not tested in this case.
- **Untested possibilities**: No evidence rules out that `b` or `d` might also depend on `training` or `breakout_groups`, or that `a`/`c` might be required under other conditions. Further episodes with differing attributes are needed to confirm exclusivity.

**Citations:**
- Trajectory R20: Initial state `["b","d","f","x","y"]` → Final state `["a","b","c","d"]` after enabling `a`/`c` and disabling `f`/`x`/`y`.  
- Reward points for toggling `a`, `c`, `f`, `x`, and `y` confirm their state changes were critical to success.
