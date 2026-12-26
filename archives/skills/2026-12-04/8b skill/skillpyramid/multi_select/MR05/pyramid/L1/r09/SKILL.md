---
name: room-setup-large-meeting-breakout-groups
description: |
  Skill for configuring large meetings with breakout groups, reusing breakout group device setup
---

### Skill: Room Setup for Large Meetings with Breakout Groups

**Purpose**  
Configures devices for large meetings with breakout groups by reusing standard breakout group setup and activating additional devices specific to large meetings.

**When to Use**  
- When `large_meeting` is true and `breakout_groups` is true.  
- As a specialized extension of breakout group configuration for large meetings.

**Inputs / Expected Context**  
- Booking attributes: `large_meeting: true`, `breakout_groups: true`.  
- Initial device states for **a**, **b**, **c**, **d**, and **x** (may vary but must be corrected to target states).  

**Workflow**  
1. [reuse skill: device-configuration-breakout-groups | when: breakout_groups = true | provides: a, b on; d, x off]  
2. **Activate device `c`** (if initially off).  
3. Confirm final states match the target configuration before calling `ready()`.  

**Verification**  
- Final `on` list must include **a**, **b**, and **c**, and exclude **d** and **x**.  
- Reward points are earned for toggling **a** (on), **b** (on), **c** (on), **d** (off), and **x** (off).  

**Constraints / Guardrails**  
- **Depends on** `breakout_groups` being true to trigger the shared configuration.  
- **No override** for device states already correct in the initial setup.  
- Must be used in conjunction with higher-level skills that handle attribute-specific rules (e.g., `training` or `presentation`).  

**Output**  
- Target device states: **a**, **b**, and **c** are **on**, **d** and **x** are **off**.  
- Ready to proceed with additional configuration for other attributes.
