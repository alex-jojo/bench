---
name: multi-select-mr05-r12
description: |
  Provisional Skill for Training Session with Remote Attendees and Presentation
---

### Provisional Skill for Training Session with Remote Attendees and Presentation

**Supported Rules:**
- **[reuse skill: enable-main-lighting-and-door-occupancy-for-large-meetings | when: large_meeting=true | provides: core lighting/occupancy setup]**
- **Enable Video Conferencing Terminal (d)**: Required for remote attendees (`remote_attendees = true`).
- **Enable Projector (c)**: Required for presentations (`presentation = true`).
- **Enable Lectern Amplification (e)**: Required for training sessions (`training = true`).

**Observations:**
- The trajectory rewards confirm that enabling **c, d, e** were valid (reward = 1 for first enable). 
- The shared skill **enable-main-lighting-and-door-occupancy-for-large-meetings** automatically enables **a (Main lighting)** and **b (Door occupancy sign)** when `large_meeting = true`.
- Enabling **f (Shared whiteboard link)** and **x (Background music)** earned 0 reward, indicating they were **not required** for this scenario.
- The final failure (`task_success = false`) was caused by including **extra devices (f, x)**, not by missing required ones.

**Unresolved Alternatives:**
- **Shared whiteboard link (f)**: Not ruled out as required in other contexts (e.g., if `presentation = true` and `breakout_groups = true`), but not needed here.
- **Background music (x)**: Evidence rules out its necessity for this specific configuration.

**Applicability:**
- This rule applies when:  
  - `training = true`,  
  - `remote_attendees = true`,  
  - `large_meeting = true`,  
  - `presentation = true`,  
  - `breakout_groups = false`.  

**Citations:**
- Trajectory **R12** confirms **a, b, c, d, e** were required (rewards = 1), while **f, x** were excluded (rewards = 0).  
- Final failure due to extra devices (`task_success = false` with `on = [a, b, c, d, e, f, x]`).  

**Conclusion:**  
Enable **c (Projector), d (Video conferencing terminal), e (Lectern amplification)** for this configuration. Avoid enabling **f** and **x** unless additional attributes (e.g., `breakout_groups = true`) are present. Core lighting/occupancy setup is delegated to the shared skill **enable-main-lighting-and-door-occupancy-for-large-meetings**.
