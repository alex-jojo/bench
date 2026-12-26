---
name: multi-select-mr12-r09
description: |
  Provisional Skill for Instance R09
---

### Provisional Skill for Instance R09

**Supported Rules:**  
- **When `presentation` is true and `large_meeting` is true**, devices **a, b, c, e** should be **on**, and **d, x** should be **off**.  
  - *Evidence:* In this episode, the booking had `presentation: true` and `large_meeting: true`. The final on-list included **a, b, c, e**, while **d** and **x** were explicitly turned off. This aligns with the target state achieved via successful tool calls.  

**Applicability:**  
- This rule applies to scenarios with **presentation** and **large_meeting** attributes, but not to other combinations (e.g., `training: true` or `breakout_groups: true`).  
- The rule does not address devices not involved in this episode (e.g., unmentioned switches).  

**Unresolved Alternatives:**  
- **Untested Possibilities:**  
  - Whether `remote_attendees` or `training` attributes influence device states (no data in this episode).  
  - Whether other devices (e.g., unmentioned switches) are required for `large_meeting` or `presentation`.  
- **Ruled Out by Evidence:**  
  - **d** and **x** being **on** in this context (they were turned off during the episode).  
  - Any dependency on `breakout_groups` (which was false here, but no alternative rules were tested).  

**Caveats:**  
- A single episode cannot establish universal rules. This skill is provisional and should be validated against additional data.  
- Conflicts may arise if other attributes (e.g., `training`) interact with `presentation` or `large_meeting`.  

**Trajectory ID:** R09  
**Observation Key:** Final on-list `["a", "b", "c", "e"]` after adjusting from initial `["b", "d", "x"]`.
