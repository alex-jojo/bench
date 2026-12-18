---
name: multi-select-mr09-r18
description: |
  Skill for training sessions with large groups and remote attendees, reusing foundational large-meeting requirements
---

### Device Requirements for Training with Large Group and Remote Attendees

**Purpose**  
Configure devices for training sessions with large groups and remote participants, leveraging foundational large-meeting infrastructure.

**When to Use**  
- When `training = true`  
- When `large_meeting = true`  
- When `remote_attendees = true`  
- With no breakout groups or presentation  

**Inputs / Expected Context**  
- `training = true`  
- `large_meeting = true`  
- `remote_attendees = true`  
- `breakout_groups = false`  
- `presentation = false`  

**Workflow**  
1. [reuse skill: large-meeting-foundational-devices | when: large_meeting = true | provides: a, b]  
2. If `remote_attendees = true`, enable `d` (Video conferencing terminal)  
3. If `training = true`, enable `e` (Lectern amplification)  
4. Always enable `a` (Main lighting) as a default requirement  

**Verification**  
- Confirm `a` and `b` from large-meeting-foundational-devices are enabled  
- Validate `d` is enabled for remote attendees  
- Ensure `e` is active for training sessions  
- No extra devices beyond required attributes  

**Constraints / Guardrails**  
- Requires `large_meeting = true` as a prerequisite  
- Does not apply to small meetings or non-training sessions  
- Overrides no other device rules - supplements with remote/audio needs  

**Output**  
- `a` (Main lighting), `b` (Door occupancy sign), `d` (Video conferencing terminal), and `e` (Lectern amplification) enabled for training with large remote groups
