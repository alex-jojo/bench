---
name: large-meeting-foundational-devices
description: |
  Enables main lighting (a) and door occupancy sign (b) as core requirements for all large meetings
---

### Large Meeting Foundational Devices

**Purpose**  
Provide the essential devices required for any large meeting, serving as a reusable base for all large meeting configurations.

**When to Use**  
- When `large_meeting = true`  
- As a prerequisite for all large meeting setups (with remote attendees, breakout groups, presentations, etc.)

**Inputs / Expected Context**  
- `large_meeting = true`  
- No other attributes (e.g., `remote_attendees`, `presentation`) are explicitly required to trigger this skill.

**Workflow**  
1. Enable **Main lighting (a)** for visibility in large spaces.  
2. Enable **Door occupancy sign (b)** to indicate room usage for large groups.  
3. Do not enable other devices (e.g., `c`, `d`, `e`, `f`, `x`, `y`) unless explicitly required by additional attributes.  

**Verification**  
- Confirm `a` and `b` are enabled in the on-list.  
- Ensure no unnecessary devices are included (validated by reward system in historical records).

**Constraints / Guardrails**  
- Only applies when `large_meeting = true`.  
- Does not override or conflict with other attribute-specific rules (e.g., `remote_attendees = true` may require additional devices).  

**Output**  
- `a` (Main lighting) and `b` (Door occupancy sign) enabled as default for large meetings.
