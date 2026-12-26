---
name: multi-select-mr10-r09
description: |
  Provisional Skill for Instance R09 with Reuse Reference
---

### Provisional Skill for Instance R09 with Reuse Reference

**Supported Rules:**
- When `training=true`, `large_meeting=true`, and `breakout_groups=true`, devices **a (Main lighting)**, **b (Door occupancy sign)**, and **d (Video conferencing terminal)** are required.  
  - Evidence: Trajectory R09 successfully enabled these devices under these conditions (initial request: large group, in-person, training, no presentation, breakout groups). The final on-list matched the required set, earning a task success.

**Unresolved Alternatives:**
- The necessity of **d (Video conferencing terminal)** when `remote_attendees=false` remains untested. While enabled here, its role in breakout groups (e.g., for virtual splits or screen sharing) is speculative.  
- **c (Projector)** and **f (Shared whiteboard link)** were not enabled in this case but might be required under other configurations (e.g., if `presentation=true`).  

**Excluded Possibilities:**
- Devices **x (Background music)** and **y (Decorative lights)** are not required here, as they were never enabled in a successful episode.  
- **e (Lectern amplification)** was not enabled, suggesting it may not be required for training sessions with breakout groups, though this is not definitively ruled out.  

**Caveat:** This rule applies only to the observed combination of attributes. A single example cannot establish universal requirements. Further data is needed to confirm or refute dependencies on `presentation`, `remote_attendees`, or other attributes.

[reuse skill: enable-video-conferencing-for-remote-attendees | when: remote_attendees=true | provides: enables device d]
