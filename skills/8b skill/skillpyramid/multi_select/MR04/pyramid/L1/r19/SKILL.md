---
name: device-requirements-large-meeting
description: |
  Ensures device requirements for large meetings with remote attendees
---

### Skill: Device Requirements for Large Meetings with Remote Attendees

**Purpose**  
Configures essential devices for large meetings, including lighting, video conferencing, and occupancy signage.

**When to Use**  
When `large_meeting` = true and `remote_attendees` = true, to ensure visibility, remote access, and room management.

**Inputs / Expected Context**  
- `large_meeting` = true (indicates a large group session)  
- `remote_attendees` = true (confirms remote participation)  

**Workflow**  
[reuse skill: main-lighting-enabling | when: unconditional enablement | provides: baseline lighting]  
1. Enable device `d` (Video conferencing terminal) when `remote_attendees` is true.  
2. Enable device `b` (Door occupancy sign) when `large_meeting` is true.  
3. Verify all required devices are in the on-list before proceeding.  

**Verification**  
- Main lighting (a) must be confirmed via the reused skill's output.  
- Video conferencing terminal (d) must be enabled when `remote_attendees` = true.  
- Door occupancy sign (b) must be enabled when `large_meeting` = true.  
- No extraneous devices should be present.  

**Constraints / Guardrails**  
- Relies on `main-lighting-enabling` for unconditional lighting activation.  
- Requires explicit `large_meeting` and `remote_attendees` attributes for device activation.  
- Cannot operate without the reused skill for lighting.  
- No attributes (e.g., `training`, `breakout_groups`) influence its necessity.
