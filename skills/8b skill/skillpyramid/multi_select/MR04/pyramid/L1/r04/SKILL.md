---
name: multi-select-mr04-r04
description: |
  Skill: Device Requirements for Training with Breakout Groups and No Remote Attendees with Main Lighting Reuse
---

### Skill: Device Requirements for Training with Breakout Groups and No Remote Attendees

**Purpose**  
Configures room devices for training sessions with breakout groups and in-person attendance only, reusing a standardized main lighting setup.

**When to Use**  
For training sessions (`training = true`), small groups (`large_meeting = false`), in-person attendance only (`remote_attendees = false`), and breakout groups (`breakout_groups = true`).

**Inputs / Expected Context**  
- `training` (boolean)  
- `large_meeting` (boolean)  
- `remote_attendees` (boolean)  
- `breakout_groups` (boolean)  

**Workflow**  
1. [reuse skill: main-lighting-enabling | when: any meeting | provides: main lighting]  
2. If `breakout_groups = true`, enable device `f` (Shared whiteboard link).  
3. If `training = true`, enable device `e` (Lectern amplification).  
4. If `remote_attendees = false`, disable device `d` (Video conferencing terminal).  

**Verification**  
- Confirm `a` (Main lighting) is enabled via the reused skill.  
- Ensure `f` (Shared whiteboard link) is enabled when `breakout_groups = true`.  
- Verify `e` (Lectern amplification) is enabled for training sessions.  
- Confirm `d` (Video conferencing terminal) is disabled when `remote_attendees = false`.  

**Constraints / Guardrails**  
- Cannot omit main lighting (`a`) due to the reused skill's universal requirement.  
- Breakout groups (`breakout_groups`) must explicitly trigger `f` (Shared whiteboard link).  
- Training sessions (`training`) must explicitly trigger `e` (Lectern amplification).  
- Remote attendees (`remote_attendees`) must explicitly disable `d` (Video conferencing terminal).  

**Output**  
The on-list must include `a` (Main lighting), `f` (Shared whiteboard link) if breakout groups are true, and `e` (Lectern amplification) if training is true. Device `d` (Video conferencing terminal) is excluded when remote attendees are false.
