---
name: device-requirements-large-meeting-remote-breakout
description: |
  Skill for enabling devices in large meetings with remote attendees and breakout groups
---

### Device Requirements for Large Meetings with Remote Attendees and Breakout Groups

**Purpose**  
Enable necessary devices for large meetings with remote attendees and breakout groups, delegating whiteboard link setup to a specialized skill.

**When to Use**  
When `large_meeting` = true, `remote_attendees` = true, and `breakout_groups` = true, regardless of `training` or `presentation` status.

**Inputs / Expected Context**  
- `large_meeting` = true  
- `remote_attendees` = true  
- `breakout_groups` = true  
- No conflicting attribute overrides

**Workflow**  
1. [reuse skill: shared-whiteboard-link-for-breakout-groups | when: breakout_groups = true | provides: enable device f]  
2. Enable video conferencing terminal (d)  
3. Enable main lighting (a)  
4. Enable door occupancy sign (b)  
5. Call `ready()` to confirm device setup  

**Verification**  
Confirm "d", "a", "b", and "f" are included in the `on` array after calling `ready()`.

**Constraints / Guardrails**  
- Only activates for large meetings with remote attendees and breakout groups.  
- Relies on the shared whiteboard link skill to handle device f activation.  
- Does not apply to meetings without breakout groups or remote attendees.  

**Output**  
The room is configured with video conferencing terminal (d), main lighting (a), door occupancy sign (b), and shared whiteboard link (f), confirmed via `ready()`.
