---
name: multi-select-mr01-r05
description: |
  Skill: Remote/Large Meeting with Breakout Groups configuration using attribute-driven rules
---

### Skill: Remote/Large Meeting with Breakout Groups  
**Purpose**  
Configure room devices for bookings with remote attendees, large groups, and breakout sessions using attribute-driven logic.  

**When to Use**  
- When `remote_attendees: true`, `large_meeting: true`, and `breakout_groups: true`  
- When delegating device state adjustments to a canonical attribute-based skill  

**Inputs / Expected Context**  
- Booking attributes: remote_attendees, large_meeting, breakout_groups  
- Current device states (on-list)  

**Workflow**  
1. [reuse skill: attribute-driven-device-configuration | when: remote_attendees: true, large_meeting: true, breakout_groups: true | provides: apply attribute-based device configuration policy]  
2. Verify devices `c`, `d`, `e`, and `f` match policy rules for the active attributes  
3. Confirm final state matches target configuration via `ready()`  

**Verification**  
- Ensure devices `c`, `d`, `e`, and `f` align with policy for remote/large breakout scenarios  
- Validate no conflicting states from overlapping attributes  

**Constraints / Guardrails**  
- Relies on fixed venue policy for device state logic  
- Cannot resolve conflicts between attributes (e.g., breakout_groups vs. training)  
- Preserves task-specific logic for attribute combinations  

**Output**  
- Updated device states compliant with booking attributes and venue policy
