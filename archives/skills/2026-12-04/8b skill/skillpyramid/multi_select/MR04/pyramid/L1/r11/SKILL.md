---
name: multi-select-mr04-r11
description: |
  Provisional Skill: Device Configuration Based on Booking Attributes using shared atomic skill
---

### Provisional Skill: Device Configuration Based on Booking Attributes

**Purpose**  
Leverage attribute-based device state determination through a shared atomic skill to configure room devices according to booking parameters.

**When to Use**  
- When setting up a room based on `presentation`, `remote_attendees`, `training`, `large_meeting`, or `breakout_groups`.  
- When device states depend on combinations of up to two attributes.  

**Inputs / Expected Context**  
- Current booking attributes: `presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`.  
- Initial device states from the room observation.  

**Workflow**  
1. **Evaluate attributes**: Check which attributes are true (e.g., `training: true`, `breakout_groups: true`).  
2. **Delegate to shared skill**: Use [reuse skill: set-device-states-by-attributes | when: attributes evaluated | provides: attribute-based device state rules] to determine target device states.  
3. **Adjust devices**: Execute `set_device(device, on)` for each device needing modification.  
4. **Confirm completion**: Call `ready()` when all required devices are correctly configured.  

**Verification**  
- Confirm devices match the final on-list after applying attribute-based rules from the shared skill.  
- Ensure no device is left in an incorrect state (e.g., `x` must be off for `large_meeting`).  

**Constraints / Guardrails**  
- Only use attributes explicitly defined in the booking context (`presentation`, `remote_attendees`, etc.).  
- Avoid modifying devices not covered by the attribute rules.  
- If multiple rules apply to a device, prioritize the most specific attribute combination.  

**Output**  
- A list of devices in the correct state based on the booking attributes.
