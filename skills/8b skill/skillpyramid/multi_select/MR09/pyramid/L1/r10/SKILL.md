---
name: multi-select-mr09-r10
description: |
  Device Requirements for Training Sessions with Remote Attendees and Presentations, reusing large-meeting foundational infrastructure
---

### Device Requirements for Training Sessions with Remote Attendees and Presentations

**Purpose**  
Configure devices for training sessions with remote attendees and presentations, leveraging foundational large-meeting infrastructure.

**When to Use**  
- When `training = true`  
- When `remote_attendees = true`  
- When `presentation = true`  
- Requires `large_meeting = true` to activate base infrastructure  

**Inputs / Expected Context**  
- `training = true`  
- `remote_attendees = true`  
- `presentation = true`  
- `large_meeting = true` (required to trigger the shared base skill)  

**Workflow**  
1. [reuse skill: large-meeting-foundational-devices | when: large_meeting = true | provides: a, b]  
2. Enable **Projector (c)** if `presentation = true`.  
3. Enable **Video conferencing terminal (d)** if `remote_attendees = true`.  
4. Enable **Lectern amplification (e)** if `training = true`.  

**Verification**  
- Confirm `a` and `b` are enabled via the reused base skill.  
- Validate `c`, `d`, and `e` are enabled based on their respective conditions.  
- Ensure no unnecessary devices are included (validated by reward system in historical records).  

**Constraints / Guardrails**  
- Requires `large_meeting = true` to activate the shared base infrastructure.  
- Does not override or conflict with other attribute-specific rules.  
- Only applies when `training = true`, `remote_attendees = true`, and `presentation = true`.

**Output**  
- `a` (Main lighting) and `b` (Door occupancy sign) enabled via foundational skill  
- `c`, `d`, and `e` enabled based on attribute conditions
