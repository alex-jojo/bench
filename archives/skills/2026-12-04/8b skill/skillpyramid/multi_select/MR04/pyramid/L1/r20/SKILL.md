---
name: multi-select-mr04-r20
description: |
  Apply attribute-based device state rules using the set-device-states-by-attributes skill
---

**Skill:**  
[reuse skill: set-device-states-by-attributes | when: presentation, remote_attendees, training, breakout_groups | provides: attribute-driven device configuration]

When `presentation` and `remote_attendees` are both true, device **a** must be turned on. When `training` is true, device **c** must be turned on. When `breakout_groups` is true, devices **x** and **y** must be turned off. These rules apply based on the observed trajectory (R20), where these adjustments resolved discrepancies between the initial state and the target setup.  

**Evidence for inclusion:**  
- Device **a** was initially off and turned on (reward 1), aligning with `presentation` and `remote_attendees` being true.  
- Device **c** was initially off and turned on (reward 1), aligning with `training` being true.  
- Devices **x** and **y** were initially on but turned off (reward 1), aligning with `breakout_groups` being true.  

**Excluded possibilities:**  
- The evidence rules out the possibility that **x** and **y** are required for remote attendees (they were turned off, indicating they were incorrect in the initial state).  
- No evidence supports that **a** or **c** depend on other attributes (e.g., `large_meeting`).  

**Unresolved alternatives:**  
- The role of `large_meeting` (false in this case) or other attributes (e.g., `breakout_groups` affecting other devices) remains untested.  
- The policy’s requirement for up to two attributes per device may apply to other devices not observed here.  

**Citation:** Trajectory R20, steps 1–5 and final `ready()` call.
