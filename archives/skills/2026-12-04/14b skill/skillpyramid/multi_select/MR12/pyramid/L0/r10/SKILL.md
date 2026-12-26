---
name: multi-select-mr12-r10
description: |
  Provisional Skill:
---

### Provisional Skill:  
**When `presentation` is true, `training` is true, and `large_meeting` is true, devices `d` and `x` must be on.**  

#### Observations:  
- In trajectory **R10**, the booking attributes included `presentation: true`, `training: true`, and `large_meeting: true`.  
- The initial state had devices `b`, `d`, and `x` on.  
- The user turned off `d` and `x` during the steps, resulting in a final on-list of `["a", "b", "c"]`.  
- Despite calling `ready()`, the task failed (`task_success: false`), indicating the final state did not meet the target.  

#### Inclusion Evidence:  
- The failure suggests that `d` and `x` were required for the setup under these conditions. Their deactivation likely violated the policy.  

#### Exclusion Evidence:  
- The attributes `remote_attendees: false` and `breakout_groups: false` do not conflict with this rule, as they were not factors in this case.  

#### Unresolved Alternatives:  
- It is unclear whether `a` and `c` are always required or if their activation was coincidental.  
- Other combinations (e.g., `d` or `x` alone) might also be valid, but this episode does not test them.  

#### Applicability:  
This rule applies to setups with **presentation + training + large_meeting**. Further testing is needed to confirm if `d` and `x` are universally required under these conditions.
