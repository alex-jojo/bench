---
name: multi-select-mr01-r08
description: |
  Configures devices for training sessions with remote attendees and large groups using shared attribute-driven logic
---

### Device Configuration for Training with Remote Attendees and Large Groups  
**Purpose**  
Adjust device states for training sessions involving remote attendees and large groups by reusing attribute-driven configuration logic.

**When to Use**  
- When booking attributes `training: true`, `large_meeting: true`, and `remote_attendees: true` are detected  

**Inputs / Expected Context**  
- Current device states (on-list)  
- Booking attributes: `training`, `large_meeting`, `remote_attendees`  

**Workflow**  
1. [reuse skill: attribute-driven-device-configuration | when: training, large_meeting, remote_attendees | provides: attribute-driven device adjustments]  
2. Confirm devices match policy rules for training, large_meeting, and remote_attendees attributes  

**Verification**  
- Validate device states match expected configuration for training with remote attendees and large groups  
- Ensure no conflicting rules from overlapping attributes  

**Constraints / Guardrails**  
- Depends on accurate attribute values for `training`, `large_meeting`, and `remote_attendees`  
- Relies on `attribute-driven-device-configuration` for device state logic  
- Does not handle device-specific overrides (e.g., `presentation` or `breakout_groups`)  

**Output**  
- Updated device states compliant with training, large_meeting, and remote_attendees attributes
