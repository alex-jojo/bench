---
name: OD-od12-h13
description: |
  **Skill for Instance H13**
---

**Skill for Instance H13**  
If the customer is a first-time order (a) **AND** a member (b), apply **"CNY 20 off"**.  

**Observations:**  
- Trajectory H13 confirms that **a (first order)** and **b (member)** are true, and the correct promotion is **"CNY 20 off"**.  
- The order channel (c: Website) and merchandise subtotal (d: <200) are false, and **f (Saturday)** is true but not required for this condition.  

**Unresolved Alternatives:**  
- Other conditions (e.g., involving **f** or **e**) are untested in this case but could apply in different scenarios.  
- The exact order of conditions (which is evaluated first) is not fully specified here, but the feedback confirms this rule holds for this instance.  

**Instance-Specific Guidance:**  
Prioritize checking **a AND b** for **"CNY 20 off"** when both are true. If false, proceed to evaluate other conditions.
