---
name: multi-select-mr05-r05
description: |
  Skill: Provisional Device Requirements for Large Meetings with Remote Attendees (builds on base devices)
---

### Skill: Provisional Device Requirements for Large Meetings with Remote Attendees

**Purpose**  
Adds video conferencing equipment to the foundational meeting setup for large remote meetings.

**When to Use**  
When `large_meeting = true` and `remote_attendees = true`, after enabling base devices for all meetings.

**Inputs / Expected Context**  
- `large_meeting` and `remote_attendees` attributes must both be true  
- Base devices (a, b) must already be enabled through [reuse skill: base-devices-setup | when: base setup | provides: lighting and occupancy indication]

**Workflow**  
1. [reuse skill: base-devices-setup | when: base setup | provides: lighting and occupancy indication]  
2. Enable **d** (Video conferencing terminal) to support remote attendees and large group visibility  

**Verification**  
Confirm **d** is enabled in the on-list, and base devices (a, b) are already active from the reused skill.

**Constraints / Guardrails**  
- Requires prior activation of base devices through the referenced skill  
- Only adds **d** for remote access; does not override base device requirements  
- Applicable only when both `large_meeting` and `remote_attendees` are true  

**Output**  
The room is equipped with base lighting/occupancy devices (a, b) and video conferencing terminal (d), suitable for large remote meetings.
