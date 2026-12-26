---
name: multi-select-mr01-r05
description: |
  Provisional Skill for Training Setup (Instance R05)
---

### Provisional Skill for Training Setup (Instance R05)

**Supported Rules Based on Observations:**
1. **Main Lighting (a)** is required for large meetings (`large_meeting = true`), as it was enabled and rewarded (observed in steps 4, reward = 1).
2. **Door Occupancy Sign (b)** is required for large meetings (`large_meeting = true`), as it was enabled and rewarded (step 3, reward = 1).
3. **Lectern Amplification (e)** is required for training sessions (`training = true`), as it was enabled and rewarded (step 2, reward = 1).
4. **Projector (c)** is required for presentations (`presentation = true`), as it was enabled and rewarded (step 7, reward = 1).

**Excluded Devices Based on Evidence:**
- **Video Conferencing Terminal (d)** is not required when `remote_attendees = false` (everyone attends in person). Enabled in step 1 but no reward (reward = 0).
- **Shared Whiteboard Link (f)** is not required in this configuration. Enabled in step 5 but no reward (reward = 0).
- **Decorative Lights (y)** are optional. Enabled in step 6 but no reward (reward = 0).

**Unresolved Alternatives:**
- The policy does not explicitly confirm whether **shared whiteboard (f)** is required for training sessions with presentations. This remains unresolved due to lack of evidence (no reward for enabling f, but no explicit exclusion in policy).
- **Background Music (x)** was not tested in this episode and remains unclassified.

**Cited Trajectory Evidence:**
- Reward = 1 for a, b, e, c (steps 2, 3, 4, 7).
- Reward = 0 for d, f, y (steps 1, 5, 6).
- Final task failure indicates extra devices (d, f, y) were included despite no reward.

**Applicability:**
This rule applies to training sessions (`training = true`) with `presentation = true`, `large_meeting = true`, and `remote_attendees = false`. Breakout groups (`breakout_groups = false`) are not a factor here.
