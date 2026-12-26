---
name: multi-select-mr08-r17
description: |
  Provisional Skill for Training Booking Setup
---

### Provisional Skill for Training Booking Setup

**Supported Rules:**
- **Enable projector (c)** when a presentation is planned (`presentation = true`), as seen in this episode (reward +1 for enabling c).
- **Enable shared whiteboard link (f)** for presentations (`presentation = true`), confirmed by reward +1 when f was enabled.
- **Enable lectern amplification (e)** for training sessions (`training = true`), as it was rewarded (+1) and likely necessary for audio in training.
- **Avoid video conferencing terminal (d)** when `remote_attendees = false` (no remote joiners), as enabling d here earned a reward but may be unnecessary.

**Observations:**
- The episode included **decorative lights (y)** and **door occupancy sign (b)**, but these were not rewarded and may be optional or context-dependent (e.g., `large_meeting` or `breakout_groups` not triggered here).
- **Main lighting (a)** was enabled but not explicitly tied to any attribute; its necessity is unresolved.

**Unresolved Alternatives:**
- Whether **door occupancy sign (b)** is required for training sessions (`training = true`) remains untested (enabled here but not confirmed by reward).
- **Main lighting (a)** may be a default requirement or optional; the evidence does not rule it out but also does not confirm it as mandatory.

**Excluded Possibilities:**
- **Video conferencing terminal (d)** is **not required** when `remote_attendees = false`, as its inclusion here likely caused the task failure (extra device).

**Cited Trajectory:**
- Episode R17: Enabled devices `f, c, y, d, a, e, b` but failed, indicating over-enabling (e.g., d, y) or missing critical exclusions.
