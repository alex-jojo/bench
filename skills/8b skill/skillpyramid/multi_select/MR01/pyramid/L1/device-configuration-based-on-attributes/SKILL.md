---
name: device-configuration-based-on-attributes
description: |
  Reuses attribute-driven device configuration logic for task-specific overrides
---

### Skill: Attribute-Driven Device Configuration (Reused)
**Purpose**  
Delegate device configuration logic to a shared skill while retaining task-specific overrides.

**When to Use**  
- When booking attributes define device state requirements  
- When explicit device deactivation (e.g., f/y) is not required  

**Inputs / Expected Context**  
- Current device states (on-list)  
- Booking attributes: breakout_groups, training, large_meeting, remote_attendees, presentation  

**Workflow**  
1. [reuse skill: attribute-driven-device-configuration | when: attributes define state requirements | provides: policy-based device configuration]  
2. Apply task-specific overrides if needed  
3. Final verification: All required devices are on, others are off  

**Verification**  
- Confirm devices match policy rules for active attributes  
- Ensure no conflicting states from overlapping attributes  

**Constraints / Guardrails**  
- Relies on fixed venue policy for device state logic  
- Cannot resolve conflicts between attributes (e.g., breakout_groups vs. training)  
- Preserves task-specific logic for attribute combinations  

**Output**  
- Updated device states compliant with booking attributes and venue policy
