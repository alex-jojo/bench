---
name: multi-select-mr01-r15
description: |
  Skill with attribute-driven device configuration and task-specific overrides
---

### Skill: Device Configuration Based on Booking Attributes with Specific Overrides  
**Purpose**  
Configures devices using a shared attribute-driven framework while handling task-specific overrides like `f` and `x` states.

**When to Use**  
- When booking attributes dictate device requirements  
- When task-specific overrides (e.g., `f`, `x`) need explicit handling  

**Inputs / Expected Context**  
- Current device states (on-list)  
- Booking attributes: `breakout_groups`, `training`, `remote_attendees`, `large_meeting`  

**Workflow**  
1. [reuse skill: attribute-driven-device-configuration | when: booking attributes are present | provides: attribute-driven device configuration]  
2. Apply task-specific overrides:  
   - Ensure `f` is **off** (confirmed by trajectory steps 1–6).  
   - Ensure `x` is **off** if breakout groups are active.  

**Verification**  
- Confirm device states match policy rules for active attributes.  
- Validate task-specific overrides (`f`, `x`) align with observed trajectory.  

**Constraints / Guardrails**  
- Depends on `attribute-driven-device-configuration` for general rules.  
- Explicitly handles overrides for `f` and `x` not covered by the shared skill.  
- Cannot resolve conflicts between attributes (e.g., `breakout_groups` vs. `training`).  

**Output**  
- Updated device states compliant with booking attributes and task-specific overrides.
