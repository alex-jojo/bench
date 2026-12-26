---
name: OD-od06-h06
description: |
  **Skill for Instance H06**
---

**Skill for Instance H06**  
If the customer is a first-time order (a), a member (b), and the order includes a store-brand item (e), then apply **"Double points"**.  

**Observations**:  
- Trajectory H06 confirms that `a`, `b`, and `e` being true triggers **"Double points"**.  
- The order was placed on Saturday (`f`), but this fact is not part of the condition that activated the promotion here.  
- Other facts (`c` false, `d` false) are irrelevant to this case.  

**Unresolved Alternatives**:  
- It is unclear whether `f` (weekend order) could independently trigger another promotion (e.g., "Free shipping") in other scenarios.  
- The role of `c` (order channel) and `d` (subtotal) in other conditions remains untested here.  

**Instance-Specific Guidance**:  
Prioritize checking for the combination of `a`, `b`, and `e` first, as this directly maps to **"Double points"** in this case.
