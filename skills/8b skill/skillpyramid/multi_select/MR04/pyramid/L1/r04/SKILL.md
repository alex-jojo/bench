---
name: multi-select-mr04-r04
description: |
  Triggers attribute-based device setup when training, large_meeting, and breakout_groups are true
---

### Skill: Conditional Device Setup for Training and Breakout Groups  
**Purpose**  
Activates the attribute-based device configuration logic when specific meeting conditions are met.  

**When to Use**  
- When `training`, `large_meeting`, and `breakout_groups` are all **true**.  
- As a wrapper for the `set-device-states-by-attributes` skill.  

**Inputs / Expected Context**  
- Booking attributes: `training`, `large_meeting`, `breakout_groups`.  
- Initial device states from the room observation.  

**Workflow**  
1. **Check conditions**: Verify if `training`, `large_meeting`, and `breakout_groups` are all **true**.  
2. **Delegate configuration**: [reuse skill: set-device-states-by-attributes | when: training, large_meeting, and breakout_groups are true | provides: attribute-based device state configuration]  
3. **Confirm completion**: Call `ready()` after device states are finalized.  

**Verification**  
- Confirm the shared skill correctly configures devices for the active attributes.  
- Ensure no manual device adjustments are made beyond the shared logic.  

**Constraints / Guardrails**  
- Only applicable when all three attributes (`training`, `large_meeting`, `breakout_groups`) are **true**.  
- Does not handle device states for other attribute combinations (e.g., `large_meeting` alone).  
- Relies on the accuracy of the shared skill's attribute-to-device mappings.  

**Output**  
- A list of devices in the correct state based on the booking attributes, as determined by the shared skill.
