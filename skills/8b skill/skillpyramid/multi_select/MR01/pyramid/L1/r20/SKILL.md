---
name: multi-select-mr01-r20
description: |
  Configures devices for training and remote attendance using attribute-driven rules
---

### Device Configuration for Training and Remote Attendance

**Purpose**  
Adjust device states based on training and remote attendance attributes using shared configuration logic.

**When to Use**  
- When `training = true` or `remote_attendees = true`  
- When conditional device activation is required for these attributes  

**Inputs / Expected Context**  
- Current device states (on-list)  
- Booking attributes: `training`, `remote_attendees`  

**Workflow**  
1. [reuse skill: attribute-driven-device-configuration | when: training = true or remote_attendees = true | provides: attribute-based device rules]  
2. Verify device states match policy rules for active attributes.  

**Verification**  
- Confirm devices `a`, `c`, and `e` are on when `training = true`.  
- Confirm devices `x` and `y` are off when `remote_attendees = true`.  
- Ensure no conflicting rules from overlapping attributes.  

**Constraints / Guardrails**  
- Relies on `attribute-driven-device-configuration` for attribute-specific logic.  
- Does not handle device-specific overrides (e.g., `presentation` or `breakout_groups`).  
- Cannot resolve conflicts between `training` and `remote_attendees` attributes.  

**Output**  
- Updated device states compliant with `training` and `remote_attendees` attributes.
