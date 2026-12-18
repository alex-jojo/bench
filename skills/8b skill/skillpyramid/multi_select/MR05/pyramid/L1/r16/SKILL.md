---
name: multi-select-mr05-r16
description: |
  Skill: Device Configuration for Large Meetings with Remote Attendees and Breakout Groups
---

### Skill: Device Configuration for Large Meetings with Remote Attendees and Breakout Groups  

**Purpose**  
Provides device setup for large meetings with remote attendees and breakout groups, building on foundational base devices.

**When to Use**  
When `large_meeting = true`, `remote_attendees = true`, `presentation = true`, and `breakout_groups = true`.

**Inputs / Expected Context**  
- Booking attributes: `large_meeting`, `remote_attendees`, `presentation`, `breakout_groups`  
- Precondition: Base devices (a, b) must be enabled via reuse.

**Workflow**  
1. [reuse skill: base-devices-setup | when: any meeting | provides: visibility and room status indication]  
2. Enable **Projector (c)** if `presentation = true`.  
3. Enable **Video conferencing terminal (d)** if `remote_attendees = true`.  
4. Enable **Shared whiteboard link (f)** if `breakout_groups = true`.  
5. Avoid enabling **Lectern amplification (e)** unless additional audio support is explicitly required.  

**Verification**  
Confirm the on-list includes `a`, `b`, and conditionally enabled devices `c`, `d`, and `f` based on attributes. Exclude `e` unless justified by unique requirements.  

**Constraints / Guardrails**  
- Base devices (a, b) are mandatory and cannot be omitted.  
- `e` is not required for the specified conditions but may be necessary in edge cases with large in-person groups.  
- No device should be enabled without explicit attribute-driven justification.  

**Output**  
The room is configured with base devices (a, b) and conditionally enabled devices (c, d, f) to support large meetings with remote attendees, presentations, and breakout groups.
