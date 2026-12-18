---
name: multi-select-mr11-r20
description: |
  Skill: Device Requirements for Training with Remote Attendees and No Presentation using shared device policy
---

### Skill: Device Requirements for Training with Remote Attendees and No Presentation using shared device policy

**Purpose**  
Determines required devices for training sessions with remote attendees and no presentation by delegating to attribute-driven device enablement logic.

**When to Use**  
- When configuring rooms for training sessions with remote participants, no presentation, and large groups.  
- When strict adherence to attribute-driven device policies is required.  

**Inputs / Expected Context**  
- Boolean attributes: `training = true`, `remote_attendees = true`, `presentation = false`, and `large_meeting = true`.  
- No additional context required beyond attribute values.  

**Workflow**  
1. **Delegate to atomic device logic**:  
   [reuse skill: device-enablement-by-attribute | when: training = true and remote_attendees = true and large_meeting = true | provides: required devices]  

**Verification**  
- Confirm devices enabled match the rule set: `c` (Projector), `d` (Video conferencing terminal), `a` (Main lighting), `b` (Door occupancy sign).  

**Constraints / Guardrails**  
- Relies on predefined attribute-to-device mappings from the referenced skill.  
- Does not handle venue-specific policies or unlisted devices.  
- Fails if attributes are undefined or conflicting.  

**Output**  
- A list of enabled devices: `c`, `d`, `a`, `b`.
