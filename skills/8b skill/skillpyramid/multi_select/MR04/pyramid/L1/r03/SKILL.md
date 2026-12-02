---
name: multi-select-mr04-r03
description: |
  Provisional Skill: Room Setup Based on Booking Attributes using attribute-based device control
---

### Provisional Skill: Room Setup Based on Booking Attributes

**Purpose**  
Configure room devices using a standardized attribute-based system to ensure consistent setup across different booking scenarios.

**When to Use**  
- When setting up a room based on booking attributes like `presentation`, `large_meeting`, or `breakout_groups`.  
- When device states need to be determined through attribute combinations.  

**Inputs / Expected Context**  
- Current booking attributes: `presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`.  
- Initial device states from the room observation.  

**Workflow**  
1. **Trigger attribute evaluation**: Use [reuse skill: set-device-states-by-attributes | when: attribute-based setup | provides: device state determination] to apply standardized rules.  
2. **Confirm completion**: Call `ready()` after all required devices are correctly configured.  

**Verification**  
- Confirm devices match the final on-list after applying attribute-based rules.  
- Ensure no device is left in an incorrect state (e.g., `y` must be off for `presentation`).  

**Constraints / Guardrails**  
- Only use attributes explicitly defined in the booking context.  
- If multiple rules apply to a device, prioritize the most specific attribute combination.  

**Output**  
- A list of devices in the correct state based on the booking attributes.
