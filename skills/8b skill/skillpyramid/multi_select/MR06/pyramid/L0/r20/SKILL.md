---
name: multi-select-mr06-r20
description: |
  Skill: Device Requirements for Large Meetings with Remote Attendees
---

### Skill: Device Requirements for Large Meetings with Remote Attendees

**Supported Rules:**  
- **Video conferencing terminal (d)** is required when `remote_attendees` is true.  
- **Door occupancy sign (b)** is required when `large_meeting` is true.  

**Applicability:**  
- These rules apply to the recorded conditions: `large_meeting = true`, `remote_attendees = true`, `training = false`, `presentation = false`, and `breakout_groups = false`.  

**Evidence:**  
- The trajectory enabled `d` (video conferencing terminal) and `b` (door occupancy sign), which aligns with the attributes. The reward for enabling `d` was **1**, confirming its necessity. The reward for `b` was **1**, indicating it was correctly included.  
- The failure occurred because **extra devices** (`a` [main lighting] and `f` [shared whiteboard link]) were enabled, which were not required under the given conditions. The reward for `f` was **0**, explicitly ruling it out as necessary.  

**Unresolved Alternatives:**  
- **Main lighting (a)**: While it might be **always required** in some setups, the evidence here does not confirm its necessity. The trajectory included it but failed, suggesting it may not be required in this specific case.  
- **Shared whiteboard link (f)**: The reward of **0** explicitly rules it out as required. However, its inclusion could be an untested possibility for meetings requiring collaboration tools.  

**Conclusion:**  
The recorded conditions necessitate `d` and `b`. The failure arose from enabling unnecessary devices (`a` and `f`), not from missing required ones. This instance does not establish a universal rule for `a`, as its inclusion did not lead to success.
