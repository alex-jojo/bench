---
name: multi-select-mr04-r08
description: |
  Provisional Skill for Training Session Setup
---

### Provisional Skill for Training Session Setup

**Supported Rules:**
- **Video conferencing terminal (d)** is required when `remote_attendees` is true (confirmed in this case by reward=1 on enable).
- **Projector (c)** is required when `presentation` is true (reward=1 on enable).
- **Main lighting (a)** is required for general room readiness (reward=1 on enable).
- **Shared whiteboard link (f)** is required for breakout groups or presentation collaboration (reward=1 on enable).

**Excluded Possibilities:**
- **Background music (x)** is **not required** for this configuration (reward=0 on enable).
- **Door occupancy sign (b)** is **not required** in this context (reward=1 on enable, but task failed, suggesting it was unnecessary).

**Unresolved Alternatives:**
- The failure to confirm task success may indicate a missing device (e.g., `lectern amplification (e)` for training sessions) or an over-inclusion (e.g., `b` or `x`). This example does not rule out such possibilities.

**Applicability:**
This skill applies to training sessions with `presentation`, `remote_attendees`, and `breakout_groups`, but not `large_meeting`. It assumes no other attributes override device requirements. Further data is needed to confirm or refute the necessity of `b` or `e`.

**Citations:**
- Trajectory R08: Enabled `d`, `c`, `a`, `f` with rewards=1, but task failed after including `b` and `x`.
