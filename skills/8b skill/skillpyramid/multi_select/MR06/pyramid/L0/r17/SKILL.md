---
name: multi-select-mr06-r17
description: |
  Skill: Device Configuration Based on Booking Attributes
---

### Skill: Device Configuration Based on Booking Attributes  
**Rules:**  
1. **Presentation (true)** → Turn **device a** on.  
2. **Remote Attendees (true)** → Turn **device d** on.  
3. **Large Meeting (true)** → Turn **devices b and c** on.  
4. **Training (false)** → Turn **device e** off (since training is false, e is not required).  

**Applicability:**  
- This rule set applies when **presentation**, **remote_attendees**, and **large_meeting** are true, and **training** is false.  
- **Breakout_groups** is irrelevant here (false), so no additional rules are triggered.  

**Unresolved Cases:**  
- **Device e** was initially on but turned off. While the rule explicitly states to turn it off when training is false, the policy allows for other untested scenarios (e.g., if e is required for a different attribute not covered here).  
- **Device e**’s off state could also be due to a default policy (e.g., "never required"), but this is not explicitly confirmed by the evidence.  

**Evidence:**  
- Trajectory **R17** shows that turning **a, b, c, d** on and **e** off succeeded.  
- The reward points (1 for each correct toggle) confirm that these changes aligned with the target state.  
- No evidence rules out alternative explanations for **e**’s state, such as a device-specific default or unaccounted attribute.  

**Limitations:**  
- This rule set is specific to the attributes in **R17**. Other bookings with different attribute combinations may require adjustments.  
- The policy allows for devices to be required by **at most two attributes**, but this skill assumes a one-to-one mapping for simplicity.  

**Citation:**  
- Trajectory **R17** confirms the success of toggling **a, b, c, d** and turning **e** off under the given attributes.
