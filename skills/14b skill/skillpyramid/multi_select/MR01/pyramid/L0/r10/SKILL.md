---
name: multi-select-mr01-r10
description: |
  Provisional Skill for Instance R10
---

### Provisional Skill for Instance R10

**Supported Rule**:  
When `breakout_groups` is true, devices **d** and **x** should be **on**. This is inferred from the observation that turning them **off** (as done in this episode) led to a failed task outcome, while the initial state (where they were **on**) included them in the starting `on-list`. The booking attributes (`training: true`, `breakout_groups: true`) suggest that breakout sessions may require additional devices (like screens or projectors) to remain active.

**Applicability**:  
This rule applies to the combination of attributes where `breakout_groups` is true. It does **not** account for other attributes (e.g., `training`, `remote_attendees`) that might also influence device states. Further evidence is needed to confirm whether `d` and `x` are universally required for `breakout_groups`.

**Unresolved Alternatives**:  
- The failure could also stem from other devices (e.g., `c`, not present in this episode) needing to be on or off.  
- The initial state (`d`, `x` on) might have been incorrect, and the user’s action of turning them off might have been correct. However, the task failure implies the final state (`a`, `b` on) did not match the target.  
- The policy may require additional conditions (e.g., `training: true` modifying device states) that are not yet tested in this case.

**Cited Evidence**:  
- Trajectory R10: `breakout_groups: true`, `initial_on` included `d` and `x`, but turning them off led to `task_success: false`.  
- The final `on-list` after steps was `["a", "b"]`, which did not meet the target state (as implied by the failed outcome).  

**Conclusion**:  
This episode supports a provisional rule that `d` and `x` should be on when `breakout_groups` is true, but further testing is required to confirm this pattern across other episodes with the same attributes. Alternative explanations (e.g., missing devices, conflicting attributes) remain unresolved.
