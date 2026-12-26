---
name: multi-select-mr08-r15
description: |
  Provisional Skill for Training Session with Remote Attendees
---

### Provisional Skill for Training Session with Remote Attendees

**Supported Rules:**
- **Enable Main lighting (a)** always when the room is occupied, regardless of other conditions.
- **Enable Door occupancy sign (b)** to indicate the room is in use, applicable for all sessions.
- **Enable Video conferencing terminal (d)** when `remote_attendees` is true (some people join remotely).
- **Enable Lectern amplification (e)** when `training` is true, even if no presentation is planned.

**Applicability:**
- This applies to a **training session** (`training=true`) with **remote attendees** (`remote_attendees=true`), **no presentation** (`presentation=false`), **small group** (`large_meeting=false`), and **no breakout groups** (`breakout_groups=false`).

**Unresolved Alternatives:**
- The inclusion of **Projector (c)** and **Background music (x)**/ **Decorative lights (y)** in the failed episode suggests they are **not required** for this configuration. However, their exclusion is not explicitly confirmed by the evidence, as the policy may vary for other attributes (e.g., `large_meeting` or `presentation`).
- **Shared whiteboard link (f)** is not mentioned in the initial request or trajectory, so its necessity remains unresolved.

**Evidence:**
- **Inclusion:** `enable_device("e")` and `enable_device("d")` were rewarded (1 point), confirming their necessity for training and remote attendees.
- **Exclusion:** `enable_device("c")`, `enable_device("x")`, and `enable_device("y")` earned 0 points, suggesting they are unnecessary in this context.
- **Outcome:** The final on-list included incorrect devices (c, x, y), leading to `task_success=false`, despite correct steps for a, b, d, e.

**Conclusion:**  
For training sessions with remote attendees, **a, b, d, e** are required. Avoid enabling **c, x, y** unless other conditions (e.g., `large_meeting`, `presentation`) are met. Further testing is needed to confirm the exclusion of **c** and the exact role of **e** in non-presentation training.
