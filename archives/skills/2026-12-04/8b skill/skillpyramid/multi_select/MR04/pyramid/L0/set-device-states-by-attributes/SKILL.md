---
name: set-device-states-by-attributes
description: |
  Determine device states based on booking attributes using up to two attributes per device
---

### Set Device States Based on Booking Attributes

**Purpose**  
Automatically configure devices according to booking attributes, applying rules that link device states to one or two attributes.

**When to Use**  
- When setting up a room based on `presentation`, `remote_attendees`, `training`, `large_meeting`, or `breakout_groups`.  
- When device states depend on combinations of up to two attributes.  

**Inputs / Expected Context**  
- Current booking attributes: `presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`.  
- Initial device states from the room observation.  

**Workflow**  
1. **Evaluate attributes**: Check which attributes are true (e.g., `training: true`, `breakout_groups: true`).  
2. **Apply rules**:  
   - [reuse skill: multi-select-mr04-r01 | when: breakout_groups is true | provides: device f state determination]  
   - For other attributes:  
     - If `training` is true → turn on device `f`.  
     - If `large_meeting` is true → turn off device `x`.  
     - If `presentation` is true → turn on device `a`.  
     - If `remote_attendees` is true → turn on device `c`.  
3. **Adjust devices**: Use `set_device(device, on)` to set each device to its target state.  
4. **Confirm completion**: Call `ready()` when all required devices are correctly configured.  

**Verification**  
- Confirm devices match the final on-list after applying attribute-based rules.  
- Ensure no device is left in an incorrect state (e.g., `x` must be off for `large_meeting`).  

**Constraints / Guardrails**  
- Only use attributes explicitly defined in the booking context (`presentation`, `remote_attendees`, etc.).  
- Avoid modifying devices not covered by the attribute rules.  
- If multiple rules apply to a device, prioritize the most specific attribute combination.  

**Output**  
- A list of devices in the correct state based on the booking attributes.
