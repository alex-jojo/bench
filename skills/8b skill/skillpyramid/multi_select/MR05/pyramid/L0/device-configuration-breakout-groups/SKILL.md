---
name: device-configuration-breakout-groups
description: |
  Ensures devices a and b are on, and devices d and x are off when breakout_groups is true
---

### Skill: Breakout Group Device Configuration

**Purpose**  
Configures essential devices for breakout group scenarios by turning on **a** and **b**, and turning off **d** and **x** when `breakout_groups = true`.

**When to Use**  
- When `breakout_groups` is explicitly set to `true` in the booking attributes.  
- As a foundational step for any skill requiring breakout group setup, regardless of other attributes (e.g., `training`, `presentation`, `remote_attendees`).  

**Inputs / Expected Context**  
- Booking attribute: `breakout_groups = true`.  
- Initial device states for **a**, **b**, **d**, and **x** (may vary but must be corrected to target states).  

**Workflow**  
1. [reuse skill: device-configuration-breakout-groups | when: breakout_groups = true | provides: device configuration for breakout groups]  
2. **Activate devices a and b** (if initially off).  
3. **Deactivate devices d and x** (if initially on).  
4. Confirm final states match the target configuration before calling `ready()`.  

**Verification**  
- Final `on` list must include **a** and **b**, and exclude **d** and **x**.  
- Reward points are earned for toggling **a** (on), **b** (on), **d** (off), and **x** (off).  

**Constraints / Guardrails**  
- **No dependency** on other attributes (`training`, `presentation`, etc.).  
- **No override** for device states already correct in the initial setup.  
- Must be used in conjunction with higher-level skills that handle attribute-specific rules (e.g., `training` or `large_meeting`).  

**Output**  
- Target device states: **a** and **b** are **on**, **d** and **x** are **off**.  
- Ready to proceed with additional configuration for other attributes.
