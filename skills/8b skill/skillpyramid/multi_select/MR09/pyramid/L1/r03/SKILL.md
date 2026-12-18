---
name: multi-select-mr09-r03
description: |
  Skill: Device Requirements for Large In-Person Meetings with Presentations (reused foundational setup)
---

### Skill: Device Requirements for Large In-Person Meetings with Presentations

**Purpose**  
Configure devices for large in-person meetings with presentations, leveraging foundational infrastructure from `large-meeting-foundational-devices`.

**When to Use**  
- When `large_meeting = true`, `remote_attendees = false`, `training = false`, and `presentation = true`  
- After initializing the `large-meeting-foundational-devices` skill for core infrastructure  

**Inputs / Expected Context**  
- `large_meeting = true` (prerequisite)  
- `presentation = true` (triggers projector requirement)  
- `remote_attendees = false` (excludes video conferencing terminal)  
- `breakout_groups = false` (excludes shared whiteboard link)  

**Workflow**  
1. [reuse skill: large-meeting-foundational-devices | when: large_meeting = true | provides: main lighting and door occupancy sign]  
2. Enable **Projector (c)** when `presentation = true`  
3. Skip **Video conferencing terminal (d)** when `remote_attendees = false`  
4. Skip **Shared whiteboard link (f)** when `breakout_groups = false`  

**Verification**  
- Confirm `a` and `b` are enabled via `large-meeting-foundational-devices`  
- Validate `c` is enabled when `presentation = true`  
- Ensure `d` and `f` are excluded when their conditions are false  

**Constraints / Guardrails**  
- Depends on `large-meeting-foundational-devices` for foundational devices  
- Overrides only attribute-specific devices (`c`, `d`, `f`)  
- Does not conflict with `remote_attendees` or `breakout_groups` logic  

**Output**  
- `a` (Main lighting), `b` (Door occupancy sign), and `c` (Projector) enabled for large in-person presentations
