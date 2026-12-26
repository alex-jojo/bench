---
name: device-configuration-attribute-combination
description: |
  High-level skill for configuring devices based on attribute-driven policies
---

### Skill: Device Configuration Based on Attribute Combinations

**Purpose**  
Define a reusable framework for determining device states through combinations of booking attributes (e.g., breakout_groups, large_meeting, training, remote_attendees, presentation).

**When to Use**  
- When configuring devices for meetings with specific attributes (e.g., breakout groups, remote attendees, training sessions).  
- When applying fixed setup policies that depend on attribute combinations.  

**Inputs / Expected Context**  
- Booking attributes: `breakout_groups`, `large_meeting`, `training`, `remote_attendees`, `presentation`.  
- Initial device states from the room observation.  

**Workflow**  
1. **Attribute Evaluation**: Analyze the booking attributes to determine which device rules apply.  
2. **Device State Determination**:  
   - Turn **on** devices required by attribute combinations (e.g., `a`, `b`, `d` for `training` + `large_meeting`).  
   - Turn **off** devices not required (e.g., `x`, `y` for `breakout_groups` + `remote_attendees`).  
3. **Policy Enforcement**: Ensure all devices align with the fixed setup rules derived from attribute interactions.  
4. **Final Check**: Call `ready()` only when all required devices are on and others are off.  

**Verification**  
- Confirm device states match the target configuration derived from attribute combinations.  
- Validate that no conflicting rules (e.g., `training` vs. `presentation`) override the policy.  

**Constraints / Guardrails**  
- Rules are **attribute-driven** and **fixed** per the venue’s policy.  
- **No merging** of skills; each lower-level skill handles specific attribute combinations.  
- **No overlapping** rules; conflicts must be resolved by explicit attribute prioritization.  

**Output**  
- A finalized device state where required devices are on, and others are off, based on the booking attributes.
