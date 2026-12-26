---
name: multi-select-mr10-r19
description: |
  Provisional Skill for Room Setup with Breakout Group Delegation
---

### Provisional Skill for Room Setup

**Supported Rule**:  
When `remote_attendees: true`, `training: true`, and `breakout_groups: true`, device **y** must be off (in addition to breakout group device activation handled by shared skill).

**Evidence**:  
- In trajectory **R19**, the booking attributes included `remote_attendees: true`, `training: true`, and `breakout_groups: true`.  
- The steps turned on **a** and **b** (earning rewards) and turned off **y** (also earning a reward).  
- Despite these actions, the task failed, indicating that additional devices (e.g., **c**, **e**, or others) may need to be adjusted based on the booking attributes.  

**Unresolved Cases**:  
- The failure suggests that additional devices (e.g., **c**, **e**, or others) may need to be adjusted based on the booking attributes.  
- The initial state included **d**, **f**, **x**, and **y** on. **d**, **f**, and **x** remained on in the final state, but their correctness is unverified.  

**Excluded Possibilities**:  
- The evidence rules out that **a**, **b**, and **y** alone are sufficient for success under these conditions.  

**Alternative Explanations**:  
- Other devices (e.g., **c**, **e**) might require specific states (on/off) based on `training` or `breakout_groups`.  
- The target state might involve interactions between multiple attributes (e.g., `training` and `breakout_groups` requiring additional configurations).  

**Applicability**:  
This rule applies to scenarios with `remote_attendees: true`, `training: true`, and `breakout_groups: true`. Further testing is needed to confirm whether additional devices or attributes influence the target state.

## Workflow
1. [reuse skill: breakout-groups-activate-a-b | when: breakout_groups: true | provides: devices a and b are on]
2. Turn off device **y** if it is not already off.

## Verification
- Confirm that both **a** and **b** are in the `on` state (via reuse reference) and **y** is in the `off` state in the final `on-list`.

## Constraints / Guardrails
- This rule applies **only** when `remote_attendees: true`, `training: true`, and `breakout_groups: true`.  
- The reuse reference for **a** and **b** is triggered independently of other attributes.  
- Does not address other devices (e.g., **d**, **x**, **y**) beyond the explicit steps in the workflow.
