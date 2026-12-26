---
name: multi-select-mr07-r19
description: |
  Device Configuration for Training with Breakout Groups
---

### Skill: Device Configuration for Training with Breakout Groups

**Purpose**  
Configures devices for training sessions with breakout groups, leveraging shared operations for breakout group requirements.

**When to Use**  
This rule applies when `training: true` and `breakout_groups: true`, with additional adjustments for training-specific device states.

**Inputs / Expected Context**  
- The booking attributes `training` and `breakout_groups` must be true.  
- The current room state may have devices in any initial state.  

**Workflow**  
1. [reuse skill: enable-devices-a-b-for-breakout-groups | when: breakout_groups: true | provides: a and b on]  
2. Check if `training` is true.  
3. If true, ensure device `e` is turned **on** and devices `d` and `y` are turned **off**.  
4. Verify device `f` is off (as per policy constraints for training).  
5. Leave all other devices unchanged unless specified by separate rules.  

**Verification**  
- Confirm devices **a**, **b**, and **e** are in the `on` state.  
- Ensure devices **d**, **y**, and **f** are in the `off` state.  
- No other devices should be altered unless required by separate rules.  

**Constraints / Guardrails**  
- This rule delegates breakout group requirements to a narrower skill and focuses on training-specific adjustments.  
- Does not override device states for other attributes like `large_meeting` or `presentation`.  

**Output**  
- Devices **a** and **b** are guaranteed to be **on** when `breakout_groups` is true.  
- Devices **e** is **on**, and **d**, **y**, **f** are **off** for training sessions.
