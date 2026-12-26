---
name: multi-select-mr07-r20
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
When **training** is true and **breakout_groups** is true, devices **a, c, e** (training-related) and **b, d, f** (breakout-related) must be on. When **large_meeting** is false, devices **x, y** must be off. These rules are supported by the trajectory where:  
- Devices **a, c, e** were turned on (training: true).  
- Devices **b, d, f** were already on (breakout_groups: true).  
- Devices **x, y** were turned off (large_meeting: false).  

**Supported Rules:**  
1. **Training (true)** → Devices **a, c, e** must be on.  
2. **Breakout_groups (true)** → Devices **b, d, f** must be on.  
3. **Large_meeting (false)** → Devices **x, y** must be off.  

**Ruled Out Possibility:**  
The policy does not require devices **x, y** to be on when **large_meeting** is false, as observed in this case.  

**Unresolved Alternative:**  
Whether **remote_attendees (true)** affects device states (e.g., requiring additional devices) is untested here. The trajectory does not include actions related to remote_attendees, so this remains unresolved.  

**Evidence Cited:**  
- Trajectory ID: R20.  
- Final on-list: ["a", "b", "c", "d", "e", "f"] (matches training + breakout groups).  
- x, y turned off due to large_meeting: false.
