---
name: device-requirements-training-remote-presentation
description: |
  Skill: Device Requirements for Training with Remote Attendees and Presentation, referencing main lighting as a shared part
---

### Skill: Device Requirements for Training with Remote Attendees and Presentation

**Purpose**  
Configures essential devices for training sessions with remote attendees and presentations, reusing main lighting as a shared baseline.

**When to Use**  
For training sessions (`training = true`) with remote attendees (`remote_attendees = true`) and presentations (`presentation = true`), excluding breakout groups (`breakout_groups = false`).

**Inputs / Expected Context**  
- `training` (boolean)  
- `remote_attendees` (boolean)  
- `presentation` (boolean)  
- `breakout_groups` (boolean)  

**Workflow**  
1. [reuse skill: main-lighting-enabling | when: any meeting | provides: main lighting]  
2. If `presentation` is true, enable device `c` (Projector).  
3. If `remote_attendees` is true, enable device `d` (Video conferencing terminal).  
4. Confirm all enabled devices via `ready()`.  

**Verification**  
- Main lighting (a) must be confirmed via the reused skill.  
- Projector (c) and Video conferencing terminal (d) must be in the on-list if their conditions are met.  
- No extraneous devices should be enabled.  

**Constraints / Guardrails**  
- Cannot omit the reused main lighting skill due to universal requirement.  
- Only enables devices explicitly tied to conditions (c, d).  
- Does not handle breakout groups or other unlisted devices.  

**Output**  
The on-list must include device `a` (via reuse), and optionally `c`/`d` based on conditions, with no errors from redundant or missing devices.
