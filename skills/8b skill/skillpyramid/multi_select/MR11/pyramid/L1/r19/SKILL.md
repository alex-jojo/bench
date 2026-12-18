---
name: multi-select-mr11-r19
description: |
  Provisional Skill: Device Requirements for Training with Large Group and Remote Attendees
---

### Provisional Skill: Device Requirements for Training with Large Group and Remote Attendees

**Purpose**  
Activates devices for training sessions with large groups and remote attendees using standardized attribute-based logic.

**When to Use**  
- When configuring rooms for training sessions where `training = true`, `large_meeting = true`, and `remote_attendees = true`.  
- When `presentation = false` and `breakout_groups = false`.  

**Inputs / Expected Context**  
- Boolean attributes: `training`, `large_meeting`, `remote_attendees`, `presentation`, and `breakout_groups`.  
- No additional context required beyond attribute values.  

**Workflow**  
1. [reuse skill: device-enablement-by-attribute | when: training = true, large_meeting = true, remote_attendees = true | provides: a, b, d, e]  

**Verification**  
- Confirm devices `a`, `b`, `d`, and `e` are enabled exactly when `large_meeting = true`, `remote_attendees = true`, and `training = true`.  
- Ensure no extraneous devices (e.g., `c`, `f`, `y`) are activated.  

**Constraints / Guardrails**  
- Relies on `device-enablement-by-attribute` to handle device activation logic.  
- Does not handle venue-specific policies or unlisted devices.  
- Fails if attributes are undefined or conflicting.  

**Output**  
- A list of enabled devices matching the required attribute conditions: `a`, `b`, `d`, and `e`.
