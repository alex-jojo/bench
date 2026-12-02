---
name: multi-select-mr01-r06
description: |
  Configures devices for breakout groups by reusing attribute-driven rules
---

### Provisional Skill: Device Configuration for Breakout Groups

**Purpose**  
Delegate breakout group device configuration to a shared attribute-driven policy while retaining task-specific context.

**When to Use**  
- When `breakout_groups` is true and `large_meeting` is true  
- When `presentation` is true and `training` is false  

**Inputs / Expected Context**  
- Current device states (on-list)  
- Booking attributes: breakout_groups, large_meeting, presentation, training  

**Workflow**  
[reuse skill: attribute-driven-device-configuration | when: breakout_groups is true and large_meeting is true and presentation is true | provides: attribute-driven device states]  
1. Evaluate booking attributes to determine device requirements.  
2. Confirm device states match policy rules for active attributes.  
3. Verify breakout-specific constraints:  
   - Device 'a' (projector) and 'e' (breakout room speaker) are on  
   - Device 'x' remains off  

**Verification**  
- Confirm device 'a' and 'e' are on, 'x' is off.  
- Ensure no conflicting rules from overlapping attributes.  

**Constraints / Guardrails**  
- Requires `breakout_groups`, `large_meeting`, and `presentation` to be true.  
- Relies on shared skill's policy for device state logic.  
- Cannot resolve conflicts between attributes (e.g., `breakout_groups` vs. `training`).  

**Output**  
- Updated device states compliant with breakout group requirements via shared policy.
