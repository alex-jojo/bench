---
name: multi-select-mr04-r06
description: |
  Configure room devices using attribute-based state determination
---

### Multi-Select MR04-R06: Attribute-Driven Device Setup

**Purpose**  
Configure room devices based on `remote_attendees` and `breakout_groups` attributes by reusing a shared attribute-based state determination system.

**When to Use**  
- When `remote_attendees` is true and `breakout_groups` is true.  
- When device states depend on combinations of these two attributes.  

**Inputs / Expected Context**  
- Booking attributes: `remote_attendees`, `breakout_groups`.  
- Initial device states from the room observation.  

**Workflow**  
1. **Check attributes**: Confirm `remote_attendees: true` and `breakout_groups: true`.  
2. **Delegate configuration**: Use the shared skill to determine device states based on these attributes.  
3. **Confirm completion**: Call `ready()` when all required devices are correctly configured.  

**Verification**  
- Confirm devices match the final on-list after applying attribute-based rules.  
- Ensure no device is left in an incorrect state (e.g., `a` and `b` must be off).  

**Constraints / Guardrails**  
- Only use `remote_attendees` and `breakout_groups` attributes.  
- Avoid modifying devices not covered by these attribute combinations.  
- If multiple rules apply, prioritize the most specific attribute combination.  

**Output**  
- A list of devices in the correct state based on the booking attributes.

[reuse skill: set-device-states-by-attributes | when: remote_attendees and breakout_groups are true | provides: attribute-driven device configuration]
