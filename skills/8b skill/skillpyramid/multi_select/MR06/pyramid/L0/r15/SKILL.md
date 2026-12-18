---
name: multi-select-mr06-r15
description: |
  Skill: Device Requirements for Training with Remote Attendees and Breakout Groups
---

### Skill: Device Requirements for Training with Remote Attendees and Breakout Groups

**Supported Rules:**  
1. **Video conferencing terminal (d)** is required when `remote_attendees` is true (confirmed by trajectory R15, step 4).  
2. **Shared whiteboard link (f)** is required when `breakout_groups` is true (confirmed by trajectory R15, step 1).  
3. **Main lighting (a)** is required for training sessions (`training` is true) (confirmed by trajectory R15, step 2).  
4. **Lectern amplification (e)** is required for training sessions (`training` is true) (confirmed by trajectory R15, step 5).  

**Unresolved Alternative:**  
- **Door occupancy sign (b)** was enabled in the successful trajectory (step 3), but its requirement is not explicitly tied to any attribute. It could be a rule for training sessions, remote attendees, or a default setup, but the evidence does not clarify its dependency.  

**Excluded Possibility:**  
- **Background music (x)** and **decorative lights (y)** are not required, as they were not enabled and the final on-list did not include them.  

**Applicability:**  
These rules apply to training sessions with remote attendees and breakout groups. However, the door occupancy sign’s requirement remains untested and may depend on additional context not specified in the policy.  

**Citation:**  
Trajectory R15’s successful on-list (`a`, `b`, `d`, `e`, `f`) validates the inclusion of devices linked to `training`, `remote_attendees`, and `breakout_groups`. The exclusion of other devices (e.g., `x`, `y`) aligns with the policy’s focus on functional necessities.
