---
name: device-requirements-large-meeting-remote-presentation
description: |
  Enables base devices for all meetings and adds projector/video conferencing for large remote presentations
---

### Skill: Device Requirements for Large Remote Presentations

**Purpose**  
Provides foundational meeting devices plus specialized equipment for large meetings with remote attendees and presentations.

**When to Use**  
When `large_meeting` is true, `remote_attendees` is true, and `presentation` is true.

**Inputs / Expected Context**  
- Meeting attributes: `large_meeting` (true), `remote_attendees` (true), `presentation` (true)  
- No explicit exclusion of base devices in policy rules  

**Workflow**  
1. [reuse skill: base-devices-setup | when: any meeting | provides: base devices]  
2. Enable **Projector (c)** when `presentation` is true and `large_meeting` is true.  
3. Enable **Video Conferencing Terminal (d)** when `remote_attendees` is true and `presentation` is true.  

**Verification**  
Confirm **Main lighting (a)**, **Door occupancy sign (b)**, **Projector (c)**, and **Video Conferencing Terminal (d)** are enabled in the on-list.  

**Constraints / Guardrails**  
- Base devices (a, b) are always required and cannot be excluded.  
- Additional devices (c, d) depend on `presentation` and `large_meeting`/`remote_attendees` attributes.  
- No dependencies on `training` or `breakout_groups` for this configuration.  

**Output**  
The room is equipped with **Main lighting (a)**, **Door occupancy sign (b)**, **Projector (c)**, and **Video Conferencing Terminal (d)**, configured for large meetings with remote attendees and presentations.
