---
name: multi-select-mr04-r03
description: |
  Skill: Device Requirements for Large Meetings with Remote Attendees and Breakout Groups
---

### Skill: Device Requirements for Large Meetings with Remote Attendees and Breakout Groups

**Purpose**  
Configures essential devices for large meetings with remote attendees and breakout groups, including baseline lighting.

**When to Use**  
For meetings where `large_meeting = true`, `remote_attendees = true`, and `breakout_groups = true`, excluding training sessions or presentations.

**Inputs / Expected Context**  
- `large_meeting = true`  
- `remote_attendees = true`  
- `breakout_groups = true`  
- `training = false`  
- `presentation = false`  

**Workflow**  
1. [reuse skill: main-lighting-enabling | when: meeting setup | provides: Main lighting (a)]  
2. Enable device `d` (Video Conferencing Terminal) for remote attendees.  
3. Enable device `f` (Shared Whiteboard Link) for breakout groups.  
4. Enable device `b` (Door Occupancy Sign) for large meetings.  

**Verification**  
- The on-list must include `a`, `b`, `d`, and `f`.  
- Device `e` (Lectern Amplification) must be excluded when `presentation = false`.  

**Constraints / Guardrails**  
- Cannot apply to training sessions (`training = true`) or meetings with presentations.  
- Main lighting (a) is always required and cannot be omitted.  
- Device `e` is explicitly excluded when `presentation = false`.  

**Output**  
The on-list contains `a` (Main lighting), `b` (Door Occupancy Sign), `d` (Video Conferencing Terminal), and `f` (Shared Whiteboard Link), confirming readiness for large meetings with remote attendees and breakout groups.
