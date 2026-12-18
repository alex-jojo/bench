---
name: device-requirements-for-training-with-breakout-groups
description: |
  Manages device setup for training sessions with presentations, large groups, and breakout groups
---

### Device Requirements for Training with Breakout Groups

**Purpose**  
Configures essential devices for training sessions with presentations, large groups, and breakout group collaboration.

**When to Use**  
For training sessions (`training` = true) with presentations (`presentation` = true), large groups (`large_meeting` = true), or breakout groups (`breakout_groups` = true). Applies to in-person attendance (`remote_attendees` = false) unless overridden.

**Inputs / Expected Context**  
- `training` = true  
- `presentation` = true  
- `large_meeting` = true  
- `breakout_groups` = true (triggers shared whiteboard link)  
- `remote_attendees` = false (avoids video conferencing terminal)  

**Workflow**  
1. **Enable Main Lighting (a)** for training sessions.  
2. **Enable Door Occupancy Sign (b)** for large meetings.  
3. **Enable Projector (c)** and **Lectern Amplification (e)** for training and presentations.  
4. [reuse skill: shared-whiteboard-link-for-breakout-groups | when: breakout_groups = true | provides: Shared whiteboard link (f)]  
5. **Verify** all enabled devices are in the final on-list.  

**Verification**  
Confirm the following devices are active:  
- `a` (Main Lighting)  
- `b` (Door Occupancy Sign)  
- `c` (Projector)  
- `e` (Lectern Amplification)  
- `f` (Shared Whiteboard Link) if `breakout_groups` = true  

**Constraints / Guardrails**  
- **Excludes** Video Conferencing Terminal (d) when `remote_attendees` = false.  
- **Requires** `breakout_groups` = true to activate shared whiteboard link (f).  
- **Does not apply** to remote-only sessions or non-training events.  
- **No dependency** on background music (x) or decorative lights (y).  

**Output**  
A fully configured room setup with lighting, occupancy signs, presentation tools, and breakout group collaboration capabilities (whiteboard link).
