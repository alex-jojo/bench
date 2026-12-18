---
name: device-requirements-training-remote-presentation
description: |
  Ensures required devices for training sessions with remote attendees, including main lighting via reuse
---

### Skill: Device Requirements for Training with Remote Attendees  
**Purpose**  
Configures essential devices for training sessions involving remote participants, including main lighting via delegated activation.

**When to Use**  
When `training = true` and `remote_attendees = true`, ensuring video conferencing and occupancy signage alongside universal lighting.

**Inputs / Expected Context**  
- `training` flag set to true  
- `remote_attendees` flag set to true  
- No breakout groups or large meeting attributes  

**Workflow**  
1. [reuse skill: main-lighting-enabling | when: unconditional enablement | provides: baseline lighting]  
2. Enable device `b` (Door occupancy sign) unconditionally.  
3. Enable device `d` (Video conferencing terminal) when `remote_attendees` is true.  

**Verification**  
- Main lighting (a) must be in the on-list via the reused skill.  
- Door occupancy sign (b) and Video conferencing terminal (d) must be enabled for valid configuration.  

**Constraints / Guardrails**  
- Main lighting (a) is always required and delegated to `main-lighting-enabling`.  
- Cannot be combined with skills that override lighting requirements.  
- `remote_attendees` must be true for this skill to activate.  
- Excludes breakout groups or large meeting configurations.

**Output**  
The on-list must include device `a` (Main lighting) and `b` (Door occupancy sign), with `d` (Video conferencing terminal) enabled if `remote_attendees` is true.
