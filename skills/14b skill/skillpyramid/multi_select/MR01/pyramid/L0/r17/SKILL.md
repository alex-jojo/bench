---
name: multi-select-mr01-r17
description: |
  Provisional Skill for Room Setup
---

### Provisional Skill for Room Setup

**Supported Rules:**
- **Enable `d` (Video conferencing terminal)** when `remote_attendees` is true (observed in R17, reward 1).
- **Enable `b` (Door occupancy sign)** when `large_meeting` is true (observed in R17, reward 1).
- **Enable `f` (Shared whiteboard link)** when `breakout_groups` is true (observed in R17, reward 1).
- **Enable `a` (Main lighting)** and **`e` (Lectern amplification)** when `large_meeting` and `breakout_groups` are both true (observed in R17, rewards 1 for both, despite no presentation or training).

**Exclusions:**
- **`x` (Background music)** is not required in this scenario (enabled in R17 but reward 0, leading to task failure).

**Unresolved Cases:**
- Whether `e` (lectern amplification) is required without `presentation` or `training` (evidence rules out necessity in this case but does not confirm universal exclusion).
- Whether `a` (main lighting) is required for all meetings or only when `large_meeting` and `breakout_groups` are true (evidence supports inclusion here but does not generalize).

**Citations:**
- R17: `d`, `b`, `f`, `a`, `e` enabled with rewards; `x` enabled with 0 reward. Task failed due to incorrect inclusion of `x`.
