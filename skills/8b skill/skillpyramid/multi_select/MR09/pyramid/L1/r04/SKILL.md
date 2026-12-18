---
name: multi-select-mr09-r04
description: |
  Skill for enabling devices in large meetings with remote attendees and breakout groups, reusing foundational lighting/sign setup
---

### Device Enablement for Large Meetings with Remote Attendees and Breakout Groups

**Purpose**  
Enable foundational large-meeting devices and attribute-specific equipment for remote collaboration and breakout sessions.

**When to Use**  
- When `large_meeting = true`  
- When `remote_attendees = true` and `breakout_groups = true`  
- As an extension of the `large-meeting-foundational-devices` skill for scenario-specific configurations

**Inputs / Expected Context**  
- `large_meeting = true`  
- `remote_attendees = true`  
- `breakout_groups = true`  
- `training = false`  
- `presentation = false`  

**Workflow**  
1. [reuse skill: large-meeting-foundational-devices | when: large_meeting = true | provides: a, b]  
2. Enable **Video conferencing terminal (d)** for remote attendees.  
3. Enable **Shared whiteboard link (f)** for breakout group collaboration.  
4. Exclude **Projector (c)**, **Lectern amplification (e)**, and **Background music (x)** based on absence of presentation and audio requirements.  

**Verification**  
- Confirm `a`, `b`, `d`, and `f` are enabled in the on-list.  
- Ensure no unnecessary devices (c, e, x) are included.  

**Constraints / Guardrails**  
- Requires `large-meeting-foundational-devices` as a prerequisite.  
- Does not apply to training sessions (`training = true`) or presentations (`presentation = true`).  
- Overrides only attribute-specific devices; base devices (a, b) remain fixed.  

**Output**  
- `a` (Main lighting), `b` (Door occupancy sign), `d` (Video conferencing), and `f` (Shared whiteboard) enabled for large meetings with remote attendees and breakout groups.
