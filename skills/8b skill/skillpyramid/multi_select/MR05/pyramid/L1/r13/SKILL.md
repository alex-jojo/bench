---
name: device-requirements-large-meetings
description: |
  Configures devices for large meetings with remote attendees and breakout groups using base devices setup
---

### Skill: Device Requirements for Large Meetings with Remote Attendees and Breakout Groups  

**Purpose**  
Configures devices for large meetings with remote attendees and breakout groups, reusing foundational lighting and signage capabilities from a standardized setup.

**When to Use**  
When `large_meeting=true`, `remote_attendees=true`, and `breakout_groups=true`, but excludes `training=true` or `presentation=true`.

**Inputs / Expected Context**  
- `large_meeting` attribute set to true  
- `remote_attendees` attribute set to true  
- `breakout_groups` attribute set to true  
- No `training` or `presentation` attributes  

**Workflow**  
1. [reuse skill: base-devices-setup | when: any meeting | provides: basic visibility and room status]  
2. Enable **Video Conferencing Terminal (d)** when `remote_attendees` is true (confirmed by reward 1 for enabling it).  
3. Enable **Shared Whiteboard Link (f)** when `breakout_groups` is true, as it was enabled and rewarded.  

**Verification**  
Confirm:  
- **Main lighting (a)** and **Door occupancy sign (b)** are active via the reused skill  
- **Video Conferencing Terminal (d)** is enabled for remote attendees  
- **Shared Whiteboard Link (f)** is active for breakout groups  

**Constraints / Guardrails**  
- Cannot override the always-required nature of base devices from `base-devices-setup`  
- Excludes `training=true` or `presentation=true` scenarios  
- **Projector (c)** remains optional and untested in this configuration  

**Output**  
The room is configured with foundational lighting/signage, video conferencing, and breakout collaboration tools for large remote-enabled meetings.
