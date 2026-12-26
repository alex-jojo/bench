---
name: multi-select-mr12-r11
description: |
  Provisional Skill: Training Session Device Requirements
---

### Provisional Skill: Training Session Device Requirements

**Supported Rules:**
- **Training sessions require the Shared whiteboard link (f)**. This is inferred from the failure in this episode, where the final on-list (`a`, `c`, `d`, `e`) excluded `f`, despite the request explicitly stating "this is a training session." The absence of `f` likely caused the task to fail, as the system expected it for training.
- **Video conferencing terminal (d)** is required when `remote_attendees` is true (as in this case). The device was correctly enabled.
- **Projector (c)** is required for `presentation` (true here), which was also correctly enabled.
- **Main lighting (a)** is always required, as it was enabled and no evidence suggests otherwise.

**Unresolved Alternatives:**
- The role of **door occupancy sign (b)** for `large_meeting` (true here) is untested. The episode does not confirm whether `b` is required for large groups.
- **Lectern amplification (e)** was enabled but its necessity is not definitively tied to any attribute (e.g., `presentation` or `training`). Alternative explanations (e.g., general audio support) remain plausible.

**Excluded Possibilities:**
- **Decorative lights (y)** and **background music (x)** are not required in this context, as they were never enabled and the task succeeded only when the on-list included `a`, `c`, `d`, `e`, and `f` (but failed here due to missing `f`).

**Evidence:**
- Trajectory `R11` shows that enabling `a`, `c`, `d`, `e` but omitting `f` resulted in `task_success: false`, suggesting `f` is required for `training: true`.
- The policy explicitly states that device requirements depend on attributes, not intuitive assumptions (e.g., `f` is not named "training" but is required for it).
