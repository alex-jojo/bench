---
name: multi-select-mr10-r01
description: |
  Device Configuration for Breakout Groups with Conditional Reuse
---

### Device Configuration for Breakout Groups with Conditional Reuse

**Purpose**  
Enforce device states for breakout groups by reusing shared training configuration logic when applicable.

**When to Use**  
- `breakout_groups` is true  
- Optionally, when `training` is also true  

**Inputs / Expected Context**  
- Booking attributes: `breakout_groups: true` (required), `training: true` (optional)  
- Initial device states may vary  

**Workflow**  
1. [reuse skill: activate-a-b-deactivate-y | when: training is true and breakout_groups is true | provides: turn on a and b, turn off y]  
2. If `training` is false but `breakout_groups` is true:  
   a. Turn on device **a** if it is off  
   b. Turn off device **d** if it is on  
   c. Turn off device **x** if it is on  

**Verification**  
- Confirm `a` is on (via shared skill or direct action)  
- Confirm `d` and `x` are off (via direct action)  
- If `training` is true, confirm `y` is off (via shared skill)  

**Constraints / Guardrails**  
- Only applies when `breakout_groups` is true  
- If `training` is true, delegates to `activate-a-b-deactivate-y` for full configuration  
- Preserves existing rules for other attribute combinations  
- Does not modify devices outside of `a`, `d`, `x`, and `y` when `training` is true  

**Output**  
- Devices `a`, `d`, and `x` are in target states  
- If `training` is true, device `y` is off
