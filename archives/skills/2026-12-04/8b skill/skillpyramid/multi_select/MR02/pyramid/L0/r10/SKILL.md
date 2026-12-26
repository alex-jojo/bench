---
name: multi-select-mr02-r10
description: |
  Skill: Device State for Breakout Groups
---

### Skill: Device State for Breakout Groups  
**Rule**: When `breakout_groups` is true, devices `d` and `x` must remain on.  
**Applicability**: This rule applies to bookings with `breakout_groups: true`, regardless of other attributes.  
**Evidence**: In trajectory R10, turning off `d` and `x` (initially on) led to task failure (`task_success: false`). The final on-list excluded these devices, suggesting they were required for the setup.  
**Unresolved Alternatives**:  
- The policy might require additional devices for `large_meeting: true` (e.g., `a` or `c`), but this case does not confirm it.  
- The initial state of `d` and `x` could have been incorrect, but the evidence does not clarify their target states.  
**Excluded Possibility**: The evidence rules out that `d` and `x` could be safely turned off for `breakout_groups: true`.  

**Citation**: Trajectory R10 shows that disabling `d` and `x` resulted in failure, implying their necessity for breakout groups.
