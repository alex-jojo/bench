---
name: multi-select-mr12-r01
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
When `breakout_groups` is true, the following devices should be on: **a**, **b**, and **f**. Devices **d** and **x** should be off. This is supported by the trajectory where, under the booking conditions (breakout_groups: true, others false), the final on-list was ["a", "b", "f"], with **d** and **x** turned off.  

**Supported Rules:**  
1. **Breakout_groups → a, b, f on**: The trajectory confirms that when breakout_groups is true, devices **a**, **b**, and **f** are required (initially off, then turned on).  
2. **Breakout_groups → d, x off**: Devices **d** and **x** were initially on but were explicitly turned off in the steps, aligning with the final on-list.  

**Unresolved Alternatives:**  
- **Possibility**: Could **f** be required by another attribute (e.g., training or presentation)? However, the booking specifies **training: false** and **presentation: false**, so **f**’s activation is uniquely tied to **breakout_groups**.  
- **Possibility**: Could **a** or **b** be required by another attribute (e.g., large_meeting)? The booking states **large_meeting: false**, so their on-state is not explained by that attribute.  

**Evidence Cited:**  
- Trajectory ID: R01.  
- Final on-list: ["a", "b", "f"] (after turning off **d** and **x**).  
- Steps: **d** and **x** were explicitly turned off, **f** turned on.  

**Policy Alignment:**  
Devices are required according to **breakout_groups** (true) and possibly other attributes (e.g., **a**, **b** for group setup). No device is required by more than two attributes (e.g., **a** and **b** are not tied to other attributes in this case).  

**Untested Possibility:**  
If **breakout_groups** were false, would **d** and **x** be required? The trajectory does not test this, so it remains unresolved.
