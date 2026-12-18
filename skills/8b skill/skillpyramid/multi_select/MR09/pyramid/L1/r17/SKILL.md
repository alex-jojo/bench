---
name: multi-select-mr09-r17
description: |
  Device Requirements for Large Meetings with Presentations and Breakout Groups using foundational devices
---

### Device Requirements for Large Meetings with Presentations and Breakout Groups

**Purpose**  
Configure devices for large meetings with presentations and breakout groups by reusing foundational setup and adding presentation-specific equipment.

**When to Use**  
- When `large_meeting = true`  
- When `presentation = true`  
- When `breakout_groups = true`  

**Inputs / Expected Context**  
- `large_meeting = true` (required)  
- `presentation = true` (triggers projector)  
- `breakout_groups = true` (may influence additional device needs)  

**Workflow**  
1. [reuse skill: large-meeting-foundational-devices | when: large_meeting = true | provides: main lighting and door occupancy sign]  
2. Enable **Projector (c)** when `presentation = true` to support presentation requirements.  

**Verification**  
- Confirm `a` (Main lighting) and `b` (Door occupancy sign) are enabled via the reused skill.  
- Verify `c` (Projector) is enabled when `presentation = true`.  
- Ensure no unnecessary devices (e.g., `d`, `f`, `e`, `x`, `y`) are included unless explicitly required.  

**Constraints / Guardrails**  
- Depends on `large-meeting-foundational-devices` for foundational devices.  
- Only adds `c` (Projector) when `presentation = true`.  
- Does not include devices for training sessions (`training = true`) or remote attendees (`remote_attendees = true`).  

**Output**  
- `a` (Main lighting) and `b` (Door occupancy sign) from `large-meeting-foundational-devices`.  
- `c` (Projector) enabled when `presentation = true`.
