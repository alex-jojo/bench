---
name: attribute-driven-device-configuration
description: |
  Configures room devices based on booking attributes using venue policy rules
---

### Skill: Attribute-Driven Device Configuration  
**Purpose**  
Configure room devices based on booking attributes like breakout_groups, training, large_meeting, remote_attendees, and presentation.  

**When to Use**  
- When booking attributes define device state requirements  
- When explicit device deactivation (e.g., f/y) is not required  

**Inputs / Expected Context**  
- Current device states (on-list)  
- Booking attributes: breakout_groups, training, large_meeting, remote_attendees, presentation  

**Workflow**  
1. Evaluate attributes to determine required device states:  
   - `breakout_groups`: Adjust a, d, x (on/off based on policy)  
   - `training`: Ensure a, b, d are on  
   - `large_meeting`: Activate a, b, e; deactivate d, f, y  
   - `remote_attendees`: Enable a, b, c; disable others  
   - `presentation`: Activate a, b, c; disable non-essential devices  
2. Apply policy rules to toggle devices one at a time, confirming each change via `ready()`  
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
