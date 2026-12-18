---
name: multi-select-mr04-r07
description: |
  Manages device requirements for training sessions with large groups and remote attendees, reusing main lighting capability
---

### Skill: Device Requirements for Training Sessions with Large Groups and Remote Attendees

**Purpose**  
Handles device requirements for training sessions with large groups and remote attendees, reusing the universal main lighting capability.

**When to Use**  
When `training = true`, `large_meeting = true`, `remote_attendees = true`, and `presentation = true`.

**Inputs / Expected Context**  
No specific inputs; this skill is triggered by the combination of training, large meeting, remote attendees, and presentation attributes.

**Workflow**  
1. [reuse skill: main-lighting-enabling | when: any meeting setup | provides: main lighting]  
2. Enable device `b` (Door occupancy sign) to indicate the room is in use.  
3. Enable device `c` (Projector) for presentation needs.  
4. Enable device `d` (Video conferencing terminal) to accommodate remote attendees.  
5. Enable device `e` (Lectern amplification) for audio support.  
6. Confirm room readiness with `ready()`.

**Verification**  
- The on-list must include devices `b`, `c`, `d`, and `e` after step 5.  
- Device `a` (Main lighting) is guaranteed by the reused skill and must be present implicitly.  
- No extraneous devices (e.g., `y`) should appear in the final on-list.

**Constraints / Guardrails**  
- This skill assumes the reused main lighting skill is always active.  
- Cannot be applied to sessions without remote attendees or presentations.  
- Device `f` (Shared whiteboard link) is excluded due to `breakout_groups = false`.  

**Output**  
The on-list contains devices `b`, `c`, `d`, and `e`, with `a` implicitly enabled via the reused skill, confirming readiness for training sessions with large groups and remote attendees.
