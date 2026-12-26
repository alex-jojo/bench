---
name: multi-select-mr03-r19
description: |
  Provisional Skill for Instance R19
---

### Provisional Skill for Instance R19

**Supported Rules:**  
- **Video conferencing terminal (d)** is **always required** when `remote_attendees` is true (observed in steps and confirmed by reward for enabling d).  
- **Lectern amplification (e)** is **required** for training sessions (`training` = true), as it was rewarded when enabled.  
- **Main lighting (a)** is **always required** (enabled early and no penalty).  
- **Door occupancy sign (b)** is **required** for `large_meeting` = true (enabled and rewarded).  

**Excluded Possibilities:**  
- **Projector (c)** is **not required** in this context (no reward for enabling c, and task failure suggests it was unnecessary).  
- **Background music (x)** is **not required** (enabled but no reward, and task failure implies it was extraneous).  

**Unresolved Alternatives:**  
- Whether **shared whiteboard link (f)** is required for training sessions (`training` = true) remains untested (not enabled in this episode).  
- The role of **decorative lights (y)** is unspecified in this context.  

**Applicability:**  
This rule applies when `training` = true, `remote_attendees` = true, `large_meeting` = true, `presentation` = false, and `breakout_groups` = false.  

**Cited Evidence:**  
- Reward for d (remote_attendees = true) and e (training = true).  
- Task failure with c and x enabled suggests they were unnecessary.  
- No reward for c (projector) in step 3, despite being enabled.  

**Note:** A single episode cannot establish universal rules (e.g., "projector is never needed for training"). Alternative explanations (e.g., projector required for training materials) remain possible but untested here.
