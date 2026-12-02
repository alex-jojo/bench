---
name: multi-select-mr01-r01
description: |
  Provisional Skill for Breakout Group Setup
---

### Provisional Skill for Breakout Group Setup

**Supported Rule:**  
When `breakout_groups` is true, devices **a** and **b** must be on, and all other devices must be off. This is inferred from the successful episode **R01**, where the final on-list `["a", "b"]` matched the target state after turning off initially-on devices **d** and **x**.

**Applicability:**  
This rule applies specifically to scenarios where `breakout_groups` is true and all other attributes (`presentation`, `remote_attendees`, `training`, `large_meeting`) are false, as in **R01**. The evidence directly links the activation of breakout groups to the on-state of **a** and **b** and the off-state of others.

**Unresolved Alternatives:**  
- **Untested Possibilities:** Other combinations of attributes (e.g., `breakout_groups` + `large_meeting`) might require different device configurations.  
- **Excluded Cases:** The evidence rules out the need for devices **d** and **x** when `breakout_groups` is true (as they were turned off in **R01**). However, this does not confirm they are never required in other contexts.  

**Caveat:** A single example cannot establish universal rules. Further testing is needed to confirm whether **a** and **b** are always required for breakout groups or if their necessity depends on additional factors.
