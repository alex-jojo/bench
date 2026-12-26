---
name: multi-select-mr01-r04
description: |
  Provisional Skill for Instance R04
---

### Provisional Skill for Instance R04

**Supported Rules:**
- **Enable Video Conferencing Terminal (d)** when `remote_attendees` is true (observed in R04, step 1).
- **Enable Main Lighting (a)** and **Door Occupancy Sign (b)** when `large_meeting` is true (observed in R04, steps 2–3).
- **Enable Lectern Amplification (e)** when `large_meeting` is true (observed in R04, step 4), though this may also depend on untested factors (e.g., presence of a speaker or AV setup).

**Applicability:**
- Devices **d, a, b, e** are required when `large_meeting` and `remote_attendees` are both true (as in R04). No evidence links these devices to `presentation`, `training`, or `breakout_groups` in this case.

**Unresolved Alternatives:**
- The inclusion of **e (Lectern Amplification)** is not directly explained by the observed attributes (`presentation` is false). This may depend on other untested conditions (e.g., group size requiring audio support regardless of presentation status).

**Citations:**
- R04: `remote_attendees` = true, `large_meeting` = true, `training` = false, `presentation` = false, `breakout_groups` = false.
- Enabled devices: `d`, `a`, `b`, `e` (task_success = true).
