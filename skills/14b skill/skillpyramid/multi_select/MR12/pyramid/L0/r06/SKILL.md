---
name: multi-select-mr12-r06
description: |
  Provisional Skill:
---

### Provisional Skill:  
**When `presentation` and `training` are both true, devices `a` and `b` must be turned on.**

#### Observations:  
- In trajectory **R06**, the booking has `presentation: true` and `training: true`. The steps turned on devices `a` and `b` (earning rewards), but the task failed. This suggests that while `a` and `b` were correctly activated, other required devices or conditions were unmet.  
- Device `x` was turned on but did **not** earn a reward, indicating it was **not required** under these conditions.  
- The initial state had `c` on, but no reward was given for changing it, implying `c` might have been in the correct state already (possibly unrelated to the booking attributes).  

#### Inclusion (Supported Rules):  
- **`a` and `b` are required when `presentation` and `training` are both true.**  
  - Evidence: Setting `a` and `b` to on earned rewards (steps 1 and 2).  

#### Exclusion (Rules Confirmed Not Applicable):  
- **`x` is not required when `presentation` and `training` are true.**  
  - Evidence: Setting `x` to on in step 3 earned **no reward**, indicating it was unnecessary.  

#### Unresolved Alternatives:  
- The failure of `task_success` despite activating `a` and `b` suggests **other untested conditions** may be required (e.g., `large_meeting` or `breakout_groups`).  
- The role of `c` (initially on) remains ambiguous—it may be required for other attributes not tested here.  

#### Applicability:  
This rule applies to bookings where `presentation: true` and `training: true`. Further data is needed to confirm interactions with `large_meeting` or `breakout_groups`.
