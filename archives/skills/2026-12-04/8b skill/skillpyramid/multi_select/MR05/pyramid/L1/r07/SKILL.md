---
name: multi-select-mr05-r07
description: |
  Configures devices for training with breakout groups using shared breakout group setup
---

### Skill: Training with Breakout Groups Configuration

**Purpose**  
Configures devices for training sessions that include breakout groups by leveraging shared breakout group setup rules and handling training-specific requirements.

**When to Use**  
- When `training` is true and `breakout_groups` is true.  
- As a specialized extension of the general breakout group configuration for training scenarios.  

**Inputs / Expected Context**  
- Booking attributes: `training = true` and `breakout_groups = true`.  
- Initial device states for **a**, **b**, **d**, **x**, and potential additional devices (e.g., **y**).  

**Workflow**  
1. [reuse skill: device-configuration-breakout-groups | when: breakout_groups = true | provides: device configuration for breakout groups]  
   - Ensures **a** and **b** are on, **d** and **x** are off.  
2. If `remote_attendees` is true:  
   - Evaluate need for additional devices (e.g., **y**).  
   - Proceed with caution, as this requirement is untested.  
3. Confirm final states match the target configuration before calling `ready()`.  

**Verification**  
- Final `on` list must include **a** and **b**, exclude **d** and **x**.  
- Additional devices (e.g., **y**) are optional and require explicit validation.  
- Reward points are earned for toggling **a** (on), **b** (on), **d** (off), and **x** (off).  

**Constraints / Guardrails**  
- **Depends on** the general breakout group configuration skill for core device states.  
- **No override** for device states already correct in the initial setup.  
- **Untested** handling of remote attendees and additional devices.  

**Output**  
- Target device states: **a** and **b** are **on**, **d** and **x** are **off**.  
- Optional configuration for remote attendees (e.g., **y**) if required.
