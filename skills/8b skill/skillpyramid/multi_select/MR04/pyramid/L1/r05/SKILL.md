---
name: device-requirements-training-breakout
description: |
  Skill: Device Requirements for Training with Breakout Groups and Large Attendees after extracting main lighting
---

### Skill: Device Requirements for Training with Breakout Groups and Large Attendees

**Purpose**  
Configures room devices for training sessions with breakout groups and large attendees, delegating baseline lighting to a dedicated skill.

**When to Use**  
For training sessions (`training = true`) with large groups (`large_meeting = true`) and breakout groups (`breakout_groups = true`).

**Inputs / Expected Context**  
- `training` flag indicating a training session  
- `large_meeting` flag for group size  
- `breakout_groups` flag for splitting into smaller groups  
- `presentation` flag for slide content  
- `remote_attendees` flag for virtual participation  

**Workflow**  
1. [reuse skill: main-lighting-enabling | when: any meeting | provides: main lighting]  
2. Enable device `b` (Door occupancy sign) if `large_meeting = true`  
3. Enable device `d` (Video conferencing terminal) if `training = true` or `breakout_groups = true`  
4. Enable device `e` (Lectern amplification) if `training = true`  
5. Enable device `f` (Shared whiteboard link) if `breakout_groups = true`  
6. Skip device `c` (Projector) if `presentation = false`  
7. Confirm activation via system status check  

**Verification**  
- Main lighting (a) must be in the on-list from the reused skill  
- Door occupancy sign (b) present if `large_meeting = true`  
- Video conferencing terminal (d) present for training or breakout groups  
- Lectern amplification (e) active for training sessions  
- Shared whiteboard link (f) enabled for breakout groups  
- Projector (c) omitted if `presentation = false`  

**Constraints / Guardrails**  
- Cannot omit main lighting (a) due to mandatory reuse  
- Video conferencing terminal (d) required for breakout groups even without remote attendees  
- No device enables beyond specified conditions  

**Output**  
The on-list must include:  
- `a` (Main lighting) from the reused skill  
- `b`, `d`, `e`, and/or `f` based on attribute values  
- Exclude `c` when `presentation = false`
