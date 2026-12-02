---
name: multi-select-mr04-r02
description: |
  Configure room devices using attribute-based state determination logic
---

### Skill: Attribute-Based Device Configuration

**Purpose**  
Delegate device state determination to a standardized attribute-to-device mapping system.

**When to Use**  
- When configuring room devices based on booking attributes like `training`, `breakout_groups`, or `remote_attendees`.  
- When device states depend on attribute evaluations from the booking context.

**Inputs / Expected Context**  
- Booking attributes: `presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`.  
- Initial device states from the room observation.

**Workflow**  
1. **Trigger shared logic**: Use the standardized attribute-to-device mapping system to determine target device states.  
2. **Execute configuration**: Call `set_device(device, on)` for each device based on the shared logic's output.  
3. **Confirm completion**: Call `ready()` when all required devices are correctly configured.

**Verification**  
- Confirm devices match the final on-list after applying attribute-based rules.  
- Ensure no device is left in an incorrect state (e.g., `x` must be off for `large_meeting`).

**Constraints / Guardrails**  
- Only use attributes explicitly defined in the booking context.  
- Avoid modifying devices not covered by the attribute rules.  

**Output**  
- A list of devices in the correct state based on the booking attributes.

[reuse skill: set-device-states-by-attributes | when: attribute-based device configuration | provides: standardized attribute-to-device mapping]
