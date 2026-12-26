---
name: multi-select-mr04-r08
description: |
  Skill: Device Configuration Based on Booking Attributes using reusable attribute-based state determination
---

### Skill: Device Configuration Based on Booking Attributes  
**Rules:**  
[reuse skill: set-device-states-by-attributes | when: attribute-based device configuration | provides: attribute-driven device state determination]

**Applicability:**  
- The rules apply to the observed episode (R08) where training, remote_attendees, and large_meeting were true, and breakout_groups was false.  
- The initial state of 'f' being on was corrected to off, aligning with the rule for breakout_groups.  

**Unresolved Alternatives:**  
- **Device 'f'** could depend on other attributes not explicitly tested (e.g., presentation). However, the evidence here rules out its necessity in this scenario.  
- **Devices 'd' and 'e'** might have additional dependencies (e.g., breakout_groups), but the current data does not confirm this.  

**Evidence Cited:**  
- Episode R08: 'a' and 'b' were turned on, 'f' was turned off, and 'd'/'e' remained on.  
- Final state matched the target configuration, confirming the rules.  

**Limitation:**  
A single episode cannot confirm universal rules. For example, 'f' might require different logic in other contexts (e.g., if breakout_groups is true).

**Workflow:**  
1. **Invoke shared logic**: Use [reuse skill: set-device-states-by-attributes] to determine target device states based on booking attributes.  
2. **Execute configuration**: Apply device state changes using `set_device(device, on)` for each required device.  
3. **Confirm completion**: Call `ready()` when all devices match the target configuration derived from attribute rules.  

**Verification:**  
- Confirm devices match the final on-list after applying attribute-based rules.  
- Ensure no device is left in an incorrect state (e.g., 'x' must be off for 'large_meeting').  

**Constraints / Guardrails:**  
- Only use attributes explicitly defined in the booking context (`presentation`, `remote_attendees`, etc.).  
- Avoid modifying devices not covered by the attribute rules.  
- If multiple rules apply to a device, prioritize the most specific attribute combination.
