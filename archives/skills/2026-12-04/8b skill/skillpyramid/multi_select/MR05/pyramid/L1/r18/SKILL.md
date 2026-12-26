---
name: multi-select-mr05-r18
description: |
  Device Configuration for Training with Remote Attendees (reuses breakout groups logic)
---

### Skill: Device Configuration for Training with Remote Attendees (reuses breakout groups logic)

**Purpose**  
Configures devices for training sessions with remote attendees by leveraging breakout group device settings when applicable.

**When to Use**  
- When `training` is **true** and `remote_attendees` is **true**.  
- When `breakout_groups` is **true** (reuse device-configuration-breakout-groups logic).  

**Inputs / Expected Context**  
- Booking attributes: `training: true`, `remote_attendees: true`.  
- Booking attribute: `breakout_groups: true` (triggers reuse of breakout group configuration).  
- Initial device states for **a**, **b**, **d**, and **x** (may vary but must be corrected to target states).  

**Workflow**  
1. **Check for breakout groups**: If `breakout_groups = true`, [reuse skill: device-configuration-breakout-groups | when: breakout_groups = true | provides: a/b on, d/x off].  
2. **Additional configuration**: Ensure device **c** is **off** (if not already handled by breakout groups logic).  
3. Confirm final states match the target configuration before calling `ready()`.  

**Verification**  
- Final `on` list must include **a** and **b**, exclude **d** and **x** (if breakout_groups = true).  
- Device **c** must be **off**.  
- Reward points are earned for toggling **a** (on), **b** (on), **d** (off), **x** (off), and **c** (off).  

**Constraints / Guardrails**  
- **No dependency** on other attributes (`presentation`, `large_meeting`, etc.) beyond `training`, `remote_attendees`, and `breakout_groups`.  
- **No override** for device states already correct in the initial setup.  
- Must be used in conjunction with higher-level skills that handle attribute-specific rules (e.g., `large_meeting`).  

**Output**  
- Target device states: **a** and **b** are **on**, **d** and **x** are **off** (if breakout_groups = true), and **c** is **off**.  
- Ready to proceed with additional configuration for other attributes.
