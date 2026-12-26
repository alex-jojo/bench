---
name: multi-select-mr11-r14
description: |
  Provisional Skill for Device Setup in Training Sessions
---

### Provisional Skill for Device Setup in Training Sessions

**Supported Rule**:  
When a training session includes a presentation and all attendees are present in person (no remote attendees), the required devices are **Main lighting (a)**, **Door occupancy sign (b)**, and **Projector (c)**. This combination was confirmed as correct in trajectory **R14**, where the task succeeded after enabling these devices.

**Applicability**:  
This rule applies to scenarios with the following conditions:  
- `training = true`  
- `presentation = true`  
- `remote_attendees = false`  

**Unresolved Alternatives**:  
- The impact of `large_meeting` or `breakout_groups` on device requirements is not tested here (both were false in this case).  
- No evidence confirms whether **Lectern amplification (e)** or **Shared whiteboard link (f)** are ever required for training sessions with presentations.  
- The role of **Background music (x)** or **Decorative lights (y)** remains unexplored in this context.  

**Excluded Possibilities**:  
- The trajectory explicitly rules out the necessity of enabling **Video conferencing terminal (d)** in this scenario (since `remote_attendees = false`).  

**Caveat**:  
This rule is provisional and derived from a single successful episode. Further testing is needed to confirm whether these device requirements hold universally under the stated conditions or vary with other attributes.
