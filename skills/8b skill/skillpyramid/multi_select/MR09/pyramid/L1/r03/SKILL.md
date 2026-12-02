---
name: multi-select-mr09-r03
description: |
  Ensures breakout group requirements with device x off and devices f/y on
---

### Provisional Skill: **Breakout Groups Require Specific Devices to Remain On**

#### **Established Observations**  
In this instance, the booking attributes included `breakout_groups: true`. The initial state had devices `f` and `y` on, but the user turned them off during setup. The task failed, indicating that the final state did not meet the required configuration. This suggests that **devices `f` and `y` were required to remain on** when `breakout_groups` is true.  

- **Evidence for Inclusion**: The trajectory shows that turning off `f` and `y` (initially on) led to a failed task. This implies that their target state was **on**, and their deactivation violated the policy.  
- **Policy Alignment**: While the policy rules are not explicitly defined, the failure after deactivating `f` and `y` under `breakout_groups: true` supports the hypothesis that these devices are required for breakout group functionality.  

#### **Unresolved Alternatives**  
- **Alternative 1**: The failure might stem from other devices (e.g., `e`, `a`, `b`, `c`, `d`) not being in the correct state. However, the steps show these devices were activated and left on, which aligns with the final on-list.  
- **Alternative 2**: The initial on-list (`e`, `f`, `y`) might have included devices that should have been off. However, the user did not modify `e`, and its presence in the final state suggests it was correct.  

#### **Key Distinction**  
- **Tested Possibility**: Turning off `f` and `y` under `breakout_groups: true` directly correlates with task failure.  
- **Excluded Possibility**: The failure does not definitively rule out other device misconfigurations, but the clear impact of `f` and `y` deactivation provides strong evidence for their required state.  

#### **Applicability**  
This skill applies specifically to scenarios where `breakout_groups: true`. It does not generalize to other attributes (e.g., `training`, `large_meeting`). Further testing is required to validate if `f` and `y` are universally required for breakout groups or context-dependent.  

**Trajectory ID**: R03  
**Citation**: The failure after deactivating `f` and `y` under `breakout_groups: true` directly supports this rule.

## Workflow
1. [reuse skill: device-x-off-breakout-groups | when: breakout_groups is true | provides: device x off]  
2. Verify devices `f` and `y` are on in the final on-list.  
3. Confirm no other devices violate breakout group requirements.  

## Verification
- Confirm device x is off and devices `f` and `y` are on in the final on-list.  
- No reward is earned for this action, as it corrects an initial incorrect state.  

## Constraints / Guardrails
- Only applies when `breakout_groups` is true.  
- Assumes device x is part of the device catalog.  
- Does not affect other devices or attributes.

## Output
- Device x is off, and devices `f` and `y` are on, aligning with breakout group requirements.
