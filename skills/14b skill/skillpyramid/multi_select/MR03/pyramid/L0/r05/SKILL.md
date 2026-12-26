---
name: multi-select-mr03-r05
description: |
  Provisional Skill for Instance R05
---

### Provisional Skill for Instance R05

**Supported Rules:**  
- **Video conferencing terminal (d)** is required when `remote_attendees` is true (observed in this episode).  
- **Projector (c)** is required when `presentation` is true (observed here).  
- **Shared whiteboard link (f)** and **lectern amplification (e)** are likely required for `presentation` and `breakout_groups` (both true in this case).  
- **Main lighting (a)** and **door occupancy sign (b)** are enabled for `large_meeting` (true here), though their necessity may depend on venue-specific policies.  

**Applicability:**  
This configuration worked for the conditions:  
- `presentation = true`  
- `remote_attendees = true`  
- `large_meeting = true`  
- `breakout_groups = true`  
- `training = false`  

**Unresolved Alternatives:**  
- The inclusion of **door occupancy sign (b)** and **main lighting (a)** might be venue-specific or tied to `large_meeting`, but no evidence rules out their necessity in other scenarios.  
- **Background music (x)** or **decorative lights (y)** were not enabled here, but their exclusion cannot be generalized (e.g., they might be required for different meeting types).  

**Cited Evidence:**  
- Successful final on-list in R05 included devices `a, b, c, d, e, f` under the described conditions.  
- No reward was given for repeated or invalid calls, confirming the correctness of the final set.  

**Note:** A single episode cannot establish universal rules. For example, `shared whiteboard link (f)` might not always be required for `breakout_groups`, and `door occupancy sign (b)` might not be tied to `large_meeting` in all cases.
