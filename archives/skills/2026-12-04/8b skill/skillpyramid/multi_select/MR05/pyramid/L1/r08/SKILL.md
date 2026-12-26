---
name: multi-select-mr05-r08
description: |
  Manages device states for training, remote attendees, and large meetings while reusing breakout group configuration
---

### Skill: Device Configuration for Training and Large Meetings

**Purpose**  
Handles device states for training sessions, remote attendees, and large meetings while delegating breakout group configuration to a dedicated skill.

**When to Use**  
- When `training` is true and `remote_attendees` is true.  
- When `large_meeting` is true.  
- As a specialized skill for scenarios requiring explicit control over devices **a**, **b**, **f**, and **e**, while relying on `device-configuration-breakout-groups` for breakout group logic.  

**Inputs / Expected Context**  
- Booking attributes: `training`, `remote_attendees`, `large_meeting`, and `breakout_groups`.  
- Initial device states for **a**, **b**, **d**, **x**, **e**, and **f** (may vary but must align with target states).  

**Workflow**  
1. [reuse skill: device-configuration-breakout-groups | when: breakout_groups = true | provides: a and b on, d and x off]  
   - *Delegates breakout group configuration to the canonical skill, ensuring **a** and **b** are on, **d** and **x** are off.*  

2. **Activate device b** (if initially off) when `training` and `remote_attendees` are true.  
   - *Evidence: Reward points confirm this device was corrected from its initial state.*  

3. **Turn device f off** if `training` and `remote_attendees` are true.  
   - *Evidence: Device **f** was initially on but was explicitly turned off, earning a reward.*  

4. **Ensure device e is on** if `large_meeting` is true.  
   - *Evidence: Device **e** remained on in the final state, implying it was already correct.*  

**Verification**  
- Final `on` list must include **a**, **b**, and **e** (if `large_meeting` is true), and exclude **f** (if `training` and `remote_attendees` are true).  
- **d** and **x** states are managed by the reused skill and must align with its target configuration.  

**Constraints / Guardrails**  
- **No direct control** over **c** or other devices not specified in this skill.  
- **Breakout group logic** is strictly delegated to `device-configuration-breakout-groups`; this skill does not reimplement it.  
- **No override** for device states already correct in the initial setup.  

**Output**  
- Target device states: **a** and **b** are **on**, **f** is **off** (if applicable), **e** is **on** (if `large_meeting` is true).  
- **d** and **x** states are managed by the reused skill.  
- Ready to proceed with additional configuration for other attributes.
