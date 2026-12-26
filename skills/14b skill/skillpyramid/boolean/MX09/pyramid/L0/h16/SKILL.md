---
name: MX-mx09-h16
description: |
  **Skill:**
---

**Skill:**  
When evaluating email priority, **P3 is the default** unless a higher priority is triggered by specific conditions. In this case, **b (customer's business affected)** is true, but **c (no workaround)** is false, and **d (deadline)** is false. Since **(b AND c) OR d** is false, and **e OR f** is also false, the **default P3** applies.  

**Unresolved Alternatives:**  
- Could a "workaround is available" (¬c) still imply urgency? Not under the current policy, as it explicitly requires **no workaround** (c) to escalate.  
- Could "customer's work is blocked" (b) alone justify a higher priority? No, as the policy requires **b AND c** (or d) to trigger a higher priority.  

**Instance-Specific Guidance:**  
- **P3** is correct here because the customer’s business is affected (b), but a workaround exists (¬c), and no deadline is stated (¬d).  
- **P1** is incorrect because the conditions for higher urgency (e.g., deadline, no workaround, or executive request) are not met.  

**Supporting Trajectory ID:** H16
