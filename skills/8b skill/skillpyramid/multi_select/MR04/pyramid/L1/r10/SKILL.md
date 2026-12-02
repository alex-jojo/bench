---
name: multi-select-mr04-r10
description: |
  Provisional Skill: Device Configuration Based on Booking Attributes using Attribute Rules
---

### Provisional Skill: Device Configuration Based on Booking Attributes using Attribute Rules

**Purpose**  
Configure room devices using pre-defined attribute-based rules, delegating device state determination to a reusable atomic skill.

**When to Use**  
- When setting up a room with attribute-driven device configurations.  
- When relying on the `set-device-states-by-attributes` skill to handle attribute-to-device mappings.  

**Inputs / Expected Context**  
- Booking attributes: `presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`.  
- Initial device states from the room observation.  

**Workflow**  
1. **Evaluate attributes**: Identify which attributes are true (e.g., `training: true`, `breakout_groups: true`).  
2. **Delegate configuration**: Use [reuse skill: set-device-states-by-attributes | when: attributes are known | provides: attribute-to-device mapping] to determine target device states.  
3. **Confirm completion**: Call `ready()` when all required devices are correctly configured.  

**Verification**  
- Confirm devices match the final on-list after applying attribute-based rules from the referenced skill.  
- Ensure no device is left in an incorrect state (e.g., `x` must be off for `large_meeting`).  

**Constraints / Guardrails**  
- Only use attributes explicitly defined in the booking context.  
- Avoid modifying devices not covered by the referenced skill's attribute rules.  
- If multiple rules apply to a device, prioritize the most specific attribute combination.  

**Output**  
- A list of devices in the correct state based on the booking attributes.
