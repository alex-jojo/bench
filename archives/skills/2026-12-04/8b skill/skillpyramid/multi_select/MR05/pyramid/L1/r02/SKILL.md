---
name: multi-select-mr05-r02
description: |
  Skill: Room Setup for Training with Breakout Groups
---

### Skill: Room Setup for Training with Breakout Groups  
**Purpose**  
Configures devices for training sessions with breakout groups, ensuring essential devices are set according to session attributes.

**When to Use**  
- When `training` is true (requires device `e` to be on).  
- When `breakout_groups` is true (reuse `device-configuration-breakout-groups` for standard device states).  

**Inputs / Expected Context**  
- Booking attribute: `training = true` or `breakout_groups = true`.  
- Initial device states for all relevant devices (a, b, d, x, e).  

**Workflow**  
1. **[reuse skill: device-configuration-breakout-groups | when: breakout_groups = true | provides: a/b on, d/x off]**  
2. **Activate device `e`** when `training` is true.  
3. Confirm final states match the combined configuration before calling `ready()`.  

**Verification**  
- Final `on` list must include **a**, **b**, and **e** (if training is true), and exclude **d** and **x**.  
- Reward points are earned for toggling **a** (on), **b** (on), **d** (off), **x** (off), and **e** (on).  

**Constraints / Guardrails**  
- **Depends on** `breakout_groups = true` for the shared skill.  
- **Training-specific rule** for `e` must be explicitly enforced.  
- No override for device states already correct in the initial setup.  

**Output**  
- Target device states: **a**, **b** (on), **d**, **x** (off), and **e** (on if training is true).  
- Ready to proceed with additional configuration for other attributes.
