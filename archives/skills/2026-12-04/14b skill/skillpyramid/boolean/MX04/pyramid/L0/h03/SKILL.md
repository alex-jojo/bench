---
name: MX-mx04-h03
description: |
  **Skill:**
---

**Skill:**  
When the customer's business is affected (b) and no workaround exists (c), or a deadline is stated (d), prioritize as **P1**. Even if the sender requests urgent action (f), this takes precedence over lower conditions but not over higher ones.  

**Observations from H03:**  
- **b (customer's work blocked)** and **c (no workaround)** are both true, satisfying the first condition (b AND c) → **P1**.  
- **d (deadline)** is also true, reinforcing the P1 priority.  
- **f (urgent request)** is true but evaluated **after** the first condition, so it does not override the P1 assignment.  

**Unresolved Alternatives:**  
- The hierarchy of conditions (b/c/d > f) may conflict with scenarios where an explicit urgent request (f) should override other factors. This requires further testing.  

**Instance-Specific Guidance:**  
Prioritize **P1** when **b AND c** or **d** are true, regardless of **f**. Reserve **P0** for cases where **a (service failure)** is true or **f** is true *without* the earlier conditions being met.
