---
name: OD-od01-h20
description: |
  **Skill for Instance H20**
---

**Skill for Instance H20**  
If the customer is a first-time order (a) **AND** is a "Member" (b), apply **"CNY 20 off"**.  

**Observations**:  
- Trajectory H20 confirms that `a` (prior orders = 0) and `b` (membership = "Member") trigger **"CNY 20 off"**.  
- Other facts (`c`, `d`, `e`, `f`) are false here, so no conflicting conditions apply.  

**Unresolved Alternatives**:  
- The structure of the three conditions is unknown beyond this case. For example, other combinations (e.g., `d` + `e` → "Free shipping") could exist but are not tested here.  

**Instance-Specific Guidance**:  
- Prioritize checking for `a` and `b` first, as they directly map to **"CNY 20 off"** in this case.  
- If `a` and `b` are false, evaluate other conditions (e.g., `d` + `e`, `f`) in order.
