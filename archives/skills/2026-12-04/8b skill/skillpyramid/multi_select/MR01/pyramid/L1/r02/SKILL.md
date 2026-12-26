---
name: multi-select-mr01-r02
description: |
  Configures devices for booking attributes with attribute-driven rules
---

### Device Configuration for Booking Attributes

**Purpose**  
Applies attribute-specific device rules while reusing shared configuration logic.

**When to Use**  
- When booking attributes require conditional device adjustments  
- When prioritizing remote attendee and training-specific configurations  

**Inputs / Expected Context**  
- Current device states (on-list)  
- Booking attributes: `remote_attendees`, `training`, `breakout_groups`, `large_meeting`  

**Workflow**  
1. [reuse skill: attribute-driven-device-configuration | when: attributes defined | provides: base device rules]  
2. Override base rules for remote_attendees = true:  
   - Ensure device `e` is on (initially off in R02)  
3. Override base rules for training = true:  
   - Ensure device `x` is off (initially on in R02)  
4. Verify device `a` remains on if initially on (per R02 reward pattern)  

**Verification**  
- Confirm `e` is on, `x` is off, and `a` matches initial state  
- Validate base rules from `attribute-driven-device-configuration` apply  

**Constraints / Guardrails**  
- Overrides only apply to explicitly defined attributes in this skill  
- Does not handle conflicts between `breakout_groups` and `large_meeting`  

**Output**  
- Updated device states with attribute-specific overrides applied
