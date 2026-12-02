---
name: room-setup-large-meeting-remote
description: |
  Configure room devices for large meetings with remote attendees using attribute-based rules
---

### Room Setup for Large Meetings with Remote Attendees

**Purpose**  
Automatically configure devices for large meetings with remote attendees by reusing attribute-based device state determination logic.

**When to Use**  
- When setting up a room where `large_meeting` is true and `remote_attendees` is true.  
- When device states depend on combinations of `large_meeting` and `remote_attendees` attributes.  

**Inputs / Expected Context**  
- Current booking attributes: `large_meeting`, `remote_attendees`.  
- Initial device states from the room observation.  

**Workflow**  
1. [reuse skill: set-device-states-by-attributes | when: large_meeting and remote_attendees | provides: attribute-driven device states]  
2. Call `ready()` to confirm completion when all required devices are correctly configured.  

**Verification**  
- Confirm devices match the final on-list after applying attribute-based rules.  
- Ensure devices `a`, `b`, and `e` are on for `large_meeting` and `remote_attendees`.  
- Allow `c` to remain off as per observed correct behavior in trajectory R18.  

**Constraints / Guardrails**  
- Only use attributes explicitly defined in the booking context (`large_meeting`, `remote_attendees`).  
- Avoid modifying devices not covered by the attribute rules.  
- If untested conditions (e.g., device `d`) affect success, they remain unaddressed per trajectory R18.  

**Output**  
- A list of devices in the correct state based on `large_meeting` and `remote_attendees` attributes.
