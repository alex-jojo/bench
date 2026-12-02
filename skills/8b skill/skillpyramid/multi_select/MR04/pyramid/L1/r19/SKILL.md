---
name: multi-select-mr04-r19
description: |
  Configure devices for large training meetings with remote attendees using attribute-based logic
---

### Provisional Skill: Device Configuration for Large Training Meetings with Remote Attendees

**Purpose**  
Delegate device state determination to attribute-based rules while maintaining task-specific workflow constraints.

**When to Use**  
- When configuring rooms for large training meetings with remote attendees  
- When attribute-driven device state logic is already encapsulated in a shared skill  

**Inputs / Expected Context**  
- Booking attributes: `training: true`, `large_meeting: true`, `remote_attendees: true`  
- Initial device states from room observation  

**Workflow**  
1. **Trigger shared logic**: Use [reuse skill: set-device-states-by-attributes | when: training: true, large_meeting: true, remote_attendees: true | provides: attribute-driven device state enforcement] to calculate target device states  
2. **Execute configuration**: Sequentially call `set_device(device, on)` for each device in the target state  
3. **Final verification**: Call `ready()` only when all required devices match the calculated state  

**Verification**  
- Confirm devices match the final on-list after applying attribute-based rules  
- Ensure no device is left in an incorrect state (e.g., `x` must be off for `large_meeting`)  

**Constraints / Guardrails**  
- Only use attributes explicitly defined in the booking context (`training`, `large_meeting`, `remote_attendees`)  
- Maintain task-specific workflow constraints while delegating state calculation  
- If multiple rules apply to a device, prioritize the most specific attribute combination  

**Output**  
- A list of devices in the correct state based on the booking attributes
