---
name: multi-select-mr02-r20
description: |
  **Skill: Room Setup Based on Booking Attributes**
---

**Skill: Room Setup Based on Booking Attributes**  
**Supported Rules:**  
1. **Presentation (true)** requires device **a** to be **on** (evidenced by trajectory R20, where `a` was turned on and rewarded).  
2. **Remote Attendees (true)** necessitates **x** and **y** to be **off** (observed in R20, where both were toggled off and rewarded).  
3. **Training (true)** mandates device **c** to be **on** (confirmed in R20, where `c` was activated and rewarded).  
4. **Breakout Groups (true)** keeps **d** and **f** **on** (final state in R20 includes these devices, consistent with their initial state).  
5. **Large Meeting (false)** may influence device states (e.g., **x** and **y** are off, as large meetings might require more resources, but this is inferred, not directly tested).  

**Unresolved Alternatives:**  
- Device **b** was initially on and remained on in the final state. Its necessity is untested; it could be required by another attribute (e.g., **presentation** or **remote_attendees**) or a default setting.  
- The role of **large_meeting** (false) in device decisions is not explicitly confirmed, as no other trajectories with `large_meeting=false` are provided for comparison.  

**Evidence Cited:**  
- Trajectory R20: `a`, `c` were turned on; `x`, `y` turned off. Final state matched the target, confirming these actions.  
- No evidence rules out alternative mappings (e.g., **b** being tied to **remote_attendees**).  

**Limitations:**  
A single instance cannot establish universal rules. For example, **device b** might be required by another attribute not tested here. Always verify against the device catalog for precise mappings.
