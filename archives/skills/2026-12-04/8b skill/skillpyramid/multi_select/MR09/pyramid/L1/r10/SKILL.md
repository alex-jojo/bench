---
name: multi-select-mr09-r10
description: |
  Skill: Remote Attendees Require Video Conferencing Device (x) to Be On Unless Breakout Groups Are Active
---

### Skill: Remote Attendees Require Video Conferencing Device (x) to Be On Unless Breakout Groups Are Active  
**Applicability**: When `remote_attendees` is true **and** `breakout_groups` is false.  
**Evidence**:  
- In the trajectory (R10), `remote_attendees` was true, and the initial state had `x` on. The user turned `x` off during the setup, which likely caused the task to fail (`task_success`: false). The reward for turning `x` off was 1, suggesting it was incorrectly modified.  
- The final on-list excluded `x`, but the target state likely required it to remain on.  

**Unresolved Alternative**:  
- If `breakout_groups` is true, could `x` be off? This is untested. The evidence does not confirm or refute this, as the policy rules are not explicitly defined.  

**Excluded Possibility**:  
- The policy does not support the idea that `x` should be off when `remote_attendees` is true. The reward for modifying `x` (turning it off) indicates the action was incorrect.  

**Workflow**  
1. [reuse skill: device-x-off-breakout-groups | when: breakout_groups is true | provides: x is off]  
2. If `breakout_groups` is false:  
   - Check if `remote_attendees` is true.  
   - If true, ensure device `x` is on.  
   - If `x` is off, set it to on.  

**Verification**  
- Confirm device `x` is off when `breakout_groups` is true.  
- Confirm device `x` is on when `remote_attendees` is true **and** `breakout_groups` is false.  

**Constraints / Guardrails**  
- Only applies when `remote_attendees` is true **and** `breakout_groups` is false.  
- If `breakout_groups` is true, the `device-x-off-breakout-groups` skill takes precedence.  
- Assumes device `x` is part of the device catalog.  

**Output**  
- Device `x` is off when `breakout_groups` is true.  
- Device `x` is on when `remote_attendees` is true **and** `breakout_groups` is false.
