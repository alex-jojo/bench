---
name: MX-mx01-h11
description: |
  Skill Induction
---

### Skill Induction

**Observation:**  
In the email (H11), the sender is an executive (e) and explicitly requests urgent action (f), while the customer's work is unaffected (¬b) and a workaround exists (¬c). A service failure (a) is reported, and a deadline (d) is stated. The correct priority assigned was **P1**.

**Provisional Skill:**  
If the email **includes a deadline (d)** and the **sender is an executive (e)**, assign **P1**, regardless of service failure (a) or urgency (f), as long as the customer’s work is **not affected (¬b)** and a **workaround exists (¬c)**. This overrides lower-priority conditions (e.g., service failure with unaffected customer).

**Unresolved Alternatives:**  
- The role of **urgency (f)** in overriding other conditions (e.g., if the deadline were not present) remains untested in this case.  
- The interaction between **workaround availability (¬c)** and **deadline (d)** could influence priority if the deadline were missed or the workaround failed.  

**Supporting Trajectory ID:**  
- **H11** confirms the priority rule: `(d AND e) → P1` when `¬b` and `¬c`.  

**Instance-Specific Guidance:**  
Prioritize based on **executive request + deadline** (d AND e) first, then evaluate service failure (a) and customer impact (b) in subsequent conditions.
