---
name: multi-select-mr08-r17
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Rule:** When `presentation` is true, `remote_attendees` is true, and `large_meeting` is true, all devices (a, b, c, d, e) must be on.  
**Applicability:** This rule applies to the recorded case (trajectory R17) where these three attributes are true.  
**Evidence:**  
- The successful setup turned on all devices (a, b, c, d, e) to meet the target state.  
- The initial state had only c and e on, requiring a, b, d to be activated.  
- The task success confirms the final on-list matched the target.  

**Unresolved Alternatives:**  
- **Possibility:** The requirement for all devices might stem from `large_meeting` alone, but the presence of `presentation` and `remote_attendees` could also contribute.  
- **Excluded:** No evidence rules out that `training` or `breakout_groups` might influence the setup, but these attributes were false in this case.  

**Caveat:** A single example cannot establish a universal rule. Other bookings with similar attributes may vary based on unobserved device-function mappings or policy nuances.  

**Cited Trajectory:** R17 (initial_on: ["c", "e"], final_on: ["a", "b", "c", "d", "e"], task_success: true).
