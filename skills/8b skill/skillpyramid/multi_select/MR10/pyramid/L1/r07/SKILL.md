---
name: multi-select-mr10-r07
description: |
  Skill: Device Configuration for Training with Breakout Groups (with shared operation reuse)
---

### Skill: Device Configuration for Training with Breakout Groups (with shared operation reuse)

**Supported Rules:**  
- **When `training` is true and `breakout_groups` is true:**  
  - Devices **a**, **b**, and **y** must be **on**.  
  - Devices **d**, **e**, and **f** must be **off**.  

**Applicability:**  
This rule applies to the booking in **R07** (training: true, breakout_groups: true). The trajectory shows that devices **a**, **b**, and **y** were correctly turned on, while **e** and **f** were turned off. However, device **d** remained on, which violates the rule, leading to a failed task.  

**Evidence:**  
- **Correct actions:** Turning on **a**, **b**, and **y** aligns with the policy for training and breakout groups.  
- **Incorrect action:** Leaving **d** on (initially on, not turned off) contradicts the rule, as **d** was not part of the target state.  
- **Reward analysis:** The steps earned 1 reward for correcting **e** and **f**, but the final state failed due to **d** remaining on.  

**Unresolved Alternatives:**  
- **Alternative explanation:** If **d** was intended to stay on for other reasons (e.g., a specific breakout group setup), the rule may require exceptions. However, the trajectory does not provide evidence for this.  
- **Untested possibility:** Could other devices (e.g., **c**) be required in this configuration? The data does not confirm or deny this.  

**Conclusion:**  
The rule is valid for **R07** but requires **d** to be off. The failure highlights the need to explicitly turn off **d** when training and breakout groups are active.

## Workflow
1. [reuse skill: activate-a-b-deactivate-y | when: training and breakout_groups | provides: a, b on; y off]
2. Turn off device **d** if it is on
3. Turn off device **e** if it is on
4. Turn off device **f** if it is on

## Verification
- Confirm `a` and `b` are on  
- Confirm `y` is off  
- Confirm `d`, `e`, and `f` are off

## Constraints / Guardrails
- Only applies when both `training` and `breakout_groups` are true  
- Explicitly handles device **d**, **e**, and **f** which require additional off-state enforcement  
- Preserves existing rules for other attribute combinations  
- Does not modify devices outside of **a**, **b**, **d**, **e**, **f**, or **y**
