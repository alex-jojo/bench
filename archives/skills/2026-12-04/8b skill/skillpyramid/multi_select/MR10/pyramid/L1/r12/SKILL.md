---
name: multi-select-mr10-r12
description: |
  Training-Driven Device Configuration with Shared Breakout Logic
---

### Skill: Training-Driven Device Configuration with Shared Breakout Logic  
**Rules:**  
- When `training` is **true**, apply the shared breakout configuration first if `breakout_groups` is also true.  
- Then, ensure devices **d, e** are **on**, and device **f** is **off**.  
- Devices **a, c** are left as-is (initially on) regardless of attributes.  
- If `training` is **false**, this rule does not apply; alternative configurations may be required.  

**Evidence:**  
- In **R12**, `training: true` triggered the activation of **b, d, e** (initially off) and deactivation of **f, y** (initially on).  
- The final state **a, b, c, d, e** matched the target, confirming these devices were required for training.  
- **Unresolved:** This rule applies only to this instance; other attributes (e.g., `presentation`, `large_meeting`) may influence device states in different contexts.  

**Exclusions:**  
- The policy does **not** require **f, y** to be off when `training` is false (e.g., a regular meeting).  
- **Untested:** Whether `presentation: true` interacts with `training: true` to modify device requirements.  

**Caveat:** A single example cannot confirm this rule applies universally. Other scenarios may require adjustments.

**Workflow**  
1. [reuse skill: activate-a-b-deactivate-y | when: `training: true` and `breakout_groups: true` | provides: ensures 'a' and 'b' are on, 'y' is off]  
2. Turn on device **d** if it is off  
3. Turn on device **e** if it is off  
4. Turn off device **f** if it is on  

**Verification**  
- Confirm `d` and `e` are on  
- Confirm `f` is off  
- Confirm shared breakout configuration (a, b, y) meets requirements  

**Constraints / Guardrails**  
- Only applies when `training` is true  
- Breakout logic is delegated to a shared skill for consistency  
- Preserves existing rules for other attribute combinations  

**Output**  
- Devices **d, e** are on  
- Device **f** is off  
- Shared breakout configuration (a, b, y) is enforced when applicable
