---
name: multi-select-mr01-r17
description: |
  Skill for configuring devices in presentation-large-meeting scenarios using shared attribute logic
---

### Skill: Device Configuration for Presentation-Large Meeting Scenario

**Purpose**  
Activate essential devices for presentations in large meetings with remote attendees using shared attribute-based configuration logic.

**When to Use**  
- When `presentation: true`, `remote_attendees: true`, `large_meeting: true`, `training: false`, and `breakout_groups: false`  
- When delegating device configuration to a shared attribute-driven policy  

**Inputs / Expected Context**  
- Current device states (on-list)  
- Booking attributes: presentation, remote_attendees, large_meeting, training, breakout_groups  

**Workflow**  
1. [reuse skill: attribute-driven-device-configuration | when: breakout_groups: false, training: false, remote_attendees: true, large_meeting: true, presentation: true | provides: attribute-based device activation]  
2. Confirm devices "a", "b", and "d" are activated per policy  
3. Verify final state matches required configuration  

**Verification**  
- Confirm devices "a", "b", and "d" are on  
- Ensure no conflicting states from overlapping attributes  

**Constraints / Guardrails**  
- Relies on shared policy for device state logic  
- Cannot resolve conflicts between attributes (e.g., breakout_groups vs. training)  
- Preserves task-specific logic for this attribute combination  

**Output**  
- Updated device states compliant with booking attributes and venue policy
