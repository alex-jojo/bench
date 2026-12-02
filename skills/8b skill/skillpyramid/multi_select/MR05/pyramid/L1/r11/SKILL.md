---
name: multi-select-mr05-r11
description: |
  Configures devices for large meetings with breakout groups by reusing shared breakout rules and adding large meeting-specific settings
---

### Skill: Large Meeting Breakout Group Configuration

**Purpose**  
Configures essential devices for large meetings with breakout groups by reusing shared breakout group rules and adding large meeting-specific settings.

**When to Use**  
- When `large_meeting` is true and `breakout_groups` is true.  
- As a specialized skill that builds on the foundational breakout group configuration.  

**Inputs / Expected Context**  
- Booking attributes: `large_meeting = true`, `breakout_groups = true`.  
- Initial device states for **a**, **b**, **c**, **d**, **f**, **x**, and **y** (may vary but must align with target states).  

**Workflow**  
1. [reuse skill: device-configuration-breakout-groups | when: breakout_groups = true | provides: a/b on, d/x off]  
2. **Activate device c** (if initially off).  
3. **Deactivate devices f and y** (if initially on).  
4. Confirm final states match the target configuration before calling `ready()`.  

**Verification**  
- Final `on` list must include **a**, **b**, and **c**, and exclude **d**, **f**, and **y**.  
- Reward points are earned for toggling **a** (on), **b** (on), **c** (on), **d** (off), **f** (off), and **y** (off).  

**Constraints / Guardrails**  
- **Depends on** `device-configuration-breakout-groups` for core breakout group setup.  
- **No override** for device states already correct in the initial setup.  
- Must be used in conjunction with higher-level skills that handle attribute-specific rules (e.g., `presentation` or `remote_attendees`).  

**Output**  
- Target device states: **a**, **b**, and **c** are **on**; **d**, **f**, and **y** are **off**.  
- Ready to proceed with additional configuration for other attributes.
