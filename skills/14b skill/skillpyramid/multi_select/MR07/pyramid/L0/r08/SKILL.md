---
name: multi-select-mr07-r08
description: |
  Provisional Skill for Room Setup
---

### Provisional Skill for Room Setup

**Supported Rules:**
- **When `training` is true, devices `a` and `b` must be on.**  
  *Evidence:* In trajectory R08, `training` was true, and devices `a` and `b` were explicitly turned on to achieve success.  
- **When `breakout_groups` is false, device `f` must be off.**  
  *Evidence:* In R08, `breakout_groups` was false, and device `f` was turned off as part of the successful setup.  

**Applicability:**  
These rules apply to the current booking attributes (`training: true`, `breakout_groups: false`). The final on-list (`a`, `b`, `d`, `e`) confirms that `a` and `b` were activated for training, while `f` was deactivated due to the absence of breakout groups.  

**Unresolved Cases:**  
- **Untested Possibilities:**  
  - Whether `remote_attendees` or `large_meeting` (both true in R08) independently influence devices `d` or `e`.  
  - Whether `training` alone (without `remote_attendees` or `large_meeting`) would still require `a` and `b` to be on.  
- **Excluded Alternatives:**  
  - The evidence rules out `f` being on when `breakout_groups` is false (as seen in R08).  
  - The initial state (`d`, `e`, `f` on) was modified, indicating that `d` and `e` are not always-on devices.  

**Note:** This skill is provisional. A single example cannot establish universal rules. Future trajectories with varying attributes (e.g., `breakout_groups: true`, `training: false`) are needed to confirm or refine these correlations.
