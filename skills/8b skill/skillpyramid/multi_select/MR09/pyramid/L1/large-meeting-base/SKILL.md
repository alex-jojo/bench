---
name: large-meeting-base
description: |
  Base devices required for large meetings: main lighting (a) and door occupancy sign (b)
---

### Large Meeting Base Setup

**Purpose**  
Provide the foundational devices required for any large meeting, regardless of other attributes.

**When to Use**  
- When `large_meeting = true`  
- As a prerequisite for all large meeting configurations (with remote attendees, breakout groups, presentations, etc.)

**Inputs / Expected Context**  
- `large_meeting = true`  
- No other attributes (e.g., `remote_attendees`, `presentation`) are explicitly required to trigger this skill.

**Workflow**  
1. [reuse skill: large-meeting-foundational-devices | when: large_meeting = true | provides: a, b]  
2. Do not enable other devices (e.g., `c`, `d`, `e`, `f`, `x`, `y`) unless explicitly required by additional attributes.  

**Verification**  
- Confirm `a` and `b` are enabled in the on-list.  
- Ensure no unnecessary devices are included (validated by reward system in historical records).

**Constraints / Guardrails**  
- Only applies when `large_meeting = true`.  
- Does not override or conflict with other attribute-specific rules (e.g., `remote_attendees = true` may require additional devices).  

**Output**  
- `a` (Main lighting) and `b` (Door occupancy sign) enabled as default for large meetings.
