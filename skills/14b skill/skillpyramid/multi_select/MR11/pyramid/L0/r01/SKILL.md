---
name: multi-select-mr11-r01
description: |
  Provisional Skill for Training Session Setup
---

### Provisional Skill for Training Session Setup

**Supported Rules:**
- **Main lighting (a)** is required for all training sessions (confirmed by reward on enable in this case).
- **Door occupancy sign (b)** is required for large meetings (enabled here, no reward penalty).
- **Projector (c)** is required when a presentation is planned (enabled here, reward granted).
- **Lectern amplification (e)** is required for training sessions (enabled here, reward granted).

**Excluded Device:**
- **Background music (x)** is not required in this context (enabled here but earned 0 reward, indicating incorrect inclusion).

**Unresolved Alternatives:**
- No evidence confirms whether **shared whiteboard link (f)** or **decorative lights (y)** are ever required for training sessions.
- The policy does not explicitly link **video conferencing terminal (d)** to remote_attendees=false (not needed here, but untested in this case).

**Applicability:**
This rule applies to training sessions with `presentation=true`, `large_meeting=true`, `remote_attendees=false`, and `breakout_groups=false`. The inclusion of `x` (background music) is explicitly ruled out here, but other scenarios (e.g., non-training events) may allow it.

**Cited Evidence:**
- Trajectory R01: Enabled `a`, `b`, `c`, `e` (rewarded), but `x` was penalized (0 reward). Final on-list failed due to extra device.
