---
name: multi-select-mr04-r05
description: |
  Configure devices for large meetings with breakout groups and remote attendees using attribute-based rules
---

### Provisional Skill: Device Configuration for Large Meetings with Breakout Groups

**Purpose**  
Configure room devices based on booking attributes using a reusable attribute-based state determination system.

**When to Use**  
- When setting up rooms with `large_meeting: true` and `breakout_groups: true`  
- When `remote_attendees: true` requires specific device configurations  

**Inputs / Expected Context**  
- Booking attributes: `presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`  
- Initial device states from the room observation  

**Workflow**  
1. [reuse skill: set-device-states-by-attributes | when: large_meeting and breakout_groups | provides: attribute-driven device configuration]  
2. Confirm completion with `ready()` after applying attribute-based rules  

**Verification**  
- Ensure devices match the final on-list after applying attribute-based rules  
- Validate that `c` is off and `a`, `b` remain on as per policy  

**Constraints / Guardrails**  
- Only use attributes explicitly defined in the booking context  
- Prioritize rules based on attribute specificity  
- Maintain device states for `a` and `b` regardless of other attributes  

**Output**  
- A list of devices in the correct state based on the booking attributes and policy requirements
