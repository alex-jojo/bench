---
name: multi-select-mr09-r05
description: |
  Provisional Skill for Device Configuration with Reuse
---

### Provisional Skill for Device Configuration with Reuse

**Supported Rules:**
- **Always Required:**  
  - `a` (Main lighting) – Enabled with reward 1, critical for basic room function.  
  - `b` (Door occupancy sign) – Enabled with reward 1, necessary to indicate room usage.  
  - `c` (Projector) – Enabled with reward 1, required for training sessions (even without a presentation).  
  - [reuse skill: enable-video-conferencing-when-remote | when: remote_attendees = true | provides: video conferencing terminal (d) enabled]  
  - `e` (Lectern amplification) – Enabled with reward 1, essential for training sessions.  

- **Never Required:**  
  - `y` (Decorative lights) – Enabled in this episode but **excluded** due to failure. No reward for enabling `y`, and its inclusion caused the final list to be invalid.  

**Unresolved Alternatives:**  
- `f` (Shared whiteboard link) – Not enabled in this episode. No evidence confirms or rules out its necessity for training sessions without explicit mention in the request.  

**Applicability:**  
This rule applies when:  
- `training = true`  
- `remote_attendees = true`  
- `large_meeting = false`  
- `presentation = false`  
- `breakout_groups = false`  

**Cited Trajectory:**  
- Episode `R05` confirms `a, b, c, d, e` are required, while `y` is excluded. The failure occurred due to the inclusion of `y`, which was not rewarded and invalidated the final list.  

**Note:** A single episode cannot establish universal rules. Alternative explanations (e.g., `f` being required in some training contexts) remain possible.
