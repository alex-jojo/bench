---
name: multi-select-mr07-r01
description: |
  Skill: Breakout Group Setup Rule with Reuse
---

### Skill: Breakout Group Setup Rule with Reuse  
**Supported Rule**: When `breakout_groups` is true, devices **a**, **b**, and **f** must be on, while devices **d** and **x** must be off. This is inferred from the trajectory where `breakout_groups: true` led to the final on-list `["a", "b", "f"]` after adjusting initial states (`d` and `x` were turned off).  

**Applicability**: This rule applies specifically to the booking attributes in this instance (`presentation: false`, `remote_attendees: false`, `training: false`, `large_meeting: false`, `breakout_groups: true`). It does not generalize to other attribute combinations.  

**Unresolved Alternatives**:  
- Could other devices (e.g., `c`, `e`, `g`) be required in different scenarios?  
- Might `d` or `x` be needed if `large_meeting` were true instead of `breakout_groups`?  

**Evidence**:  
- **Inclusion**: The trajectory shows `d` and `x` were turned off, and `f` was turned on, aligning with the final on-list.  
- **Exclusion**: No evidence supports `d` or `x` being required for `breakout_groups`.  
- **Untested Possibility**: Rules involving other attributes (e.g., `large_meeting`) may require different device states, but this instance does not provide data.  

**Caveat**: This rule is specific to the observed conditions and cannot be generalized as an absolute policy.

## Workflow  
1. Check if `breakout_groups` is true.  
2. [reuse skill: enable-devices-a-b-breakout-groups | when: breakout_groups: true | provides: ensures a and b are on]  
3. Turn device **f** on.  
4. Turn devices **d** and **x** off.  

## Verification  
- Confirm devices **a** and **b** are in the `on` state after execution (via reused skill).  
- Confirm device **f** is `on` and devices **d** and **x** are `off`.  
- No other devices should be altered unless required by separate rules.  

## Constraints / Guardrails  
- This rule is **narrower** than broader skills (e.g., r01, r03, r04) and does not override their additional requirements.  
- Does not handle device states for other attributes like `training` or `large_meeting`.  
- Relies on the `enable-devices-a-b-breakout-groups` skill to ensure **a** and **b** are explicitly set to `on`.
