---
name: multi-select-mr10-r04
description: |
  Provisional Skill with Reused Breakout Group Activation
---

### Provisional Skill

**Rule:**  
When `breakout_groups` is true, devices **a**, **b**, and **d** should be turned on. This rule delegates the activation of **a** and **b** to a shared lower-level skill while maintaining independent control over **d**.

**Applicability:**  
This rule is supported by the successful episode **R04**, where `breakout_groups` was true, and the final on-list included **a**, **b**, and **d** (while **e**, **f**, and **y** were turned off). The task succeeded after enabling these three devices and disabling others.

**Workflow:**  
1. [reuse skill: breakout-groups-activate-a-b | when: breakout_groups is true | provides: devices a and b on]  
2. Turn on device **d** if it is not already on.

**Verification:**  
- Confirm that **a**, **b**, and **d** are in the `on` state in the final `on-list`.

**Constraints / Guardrails:**  
- This rule applies **only** when `breakout_groups` is true. Other attributes (e.g., `training`, `large_meeting`) are not considered here.  
- Device **d** is explicitly managed in this skill, while **a** and **b** are delegated to the shared skill.

**Output:**  
- Devices **a**, **b**, and **d** are on, satisfying the breakout group configuration requirement and any additional context-specific needs for **d**.
