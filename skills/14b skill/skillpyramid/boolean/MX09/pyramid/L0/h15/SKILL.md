---
name: MX-mx09-h15
description: |
  **Skill Induction for Priority Labeling**
---

**Skill Induction for Priority Labeling**

**Observations from H15:**  
- **b (customer business affected)** and **d (deadline stated)** are both **true**.  
- **e (executive sender)** is true, but **f (urgent request)** is **false**.  
- **a (service failure)** and **c (no workaround)** are **false**.  

**Provisional Skill:**  
If the email confirms **customer business is affected (b)** and a **deadline is stated (d)**, assign **P1** unless a higher-priority condition (e.g., service failure or urgent request) is met.  

**Unresolved Alternatives:**  
- Could **e (executive sender)** alone justify a higher priority? Not in this case, as **f (urgent request)** was explicitly avoided.  
- Could **d (deadline)** alone trigger a higher priority? No—**b (customer impact)** is required for this condition.  

**Instance-Specific Guidance:**  
Prioritize **P1** when **b AND d** are true, even if **e** is true but **f** is false. This aligns with the example where the deadline and customer impact override the executive sender’s role.  

**Cited Trajectory:** H15.
