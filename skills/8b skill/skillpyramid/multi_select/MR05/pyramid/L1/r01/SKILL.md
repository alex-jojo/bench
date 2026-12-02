---
name: multi-select-mr05-r01
description: |
  Skill: Device Configuration for Breakout Groups with Reused Subskill
---

### Skill: Device Configuration for Breakout Groups

**Supported Rules:**  
- Applies the reusable configuration for breakout groups by delegating to the `device-configuration-breakout-groups` skill.  

**Applicability:**  
This skill is triggered when `breakout_groups = true`. It relies on the shared subskill to handle device states for **a**, **b**, **d**, and **x**. Other attributes like `training` or `presentation` are managed by higher-level workflows.  

**Evidence:**  
- In **R01**, `breakout_groups = true`, and the successful setup confirmed the shared subskill's configuration was critical.  
- The final `on` list after `ready()` aligned with the subskill's target state of `["a", "b"]`.  

**Unresolved Alternatives:**  
- No evidence supports dependencies on `training` or `presentation` for this configuration.  

**Excluded Possibility:**  
- The setup does **not** require `remote_attendees` to be true for these rules to apply.  

**Limitation:**  
This skill is derived from a single instance and cannot establish universal rules. Other scenarios with `breakout_groups = true` may involve different device configurations.  

**Workflow**  
1. [reuse skill: device-configuration-breakout-groups | when: breakout_groups = true | provides: configure a/b on, d/x off]  
2. Confirm the shared subskill's output matches the target configuration before calling `ready()`.  

**Verification**  
- Final `on` list must reflect the subskill's output: **a** and **b** are **on**, **d** and **x** are **off**.  
- Reward points are earned for toggling devices as specified by the subskill.  

**Constraints / Guardrails**  
- **No dependency** on other attributes (`training`, `presentation`, etc.).  
- **No override** for device states already correct in the initial setup.  
- Must be used in conjunction with higher-level skills that handle attribute-specific rules (e.g., `training` or `large_meeting`).  

**Output**  
- Target device states: **a** and **b** are **on**, **d** and **x** are **off**.  
- Ready to proceed with additional configuration for other attributes.
