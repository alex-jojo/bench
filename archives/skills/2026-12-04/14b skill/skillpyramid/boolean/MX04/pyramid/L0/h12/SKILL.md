---
name: MX-mx04-h12
description: |
  **Skill:**
---

**Skill:**  
When an executive (e) explicitly requests urgent action (f), prioritize **P1** unless a service failure (a), business impact (b), and no workaround (c) are all true. This case shows that even with no workaround (c), the presence of e and f triggers P1, not P0.  

**Observations:**  
- **e (executive)** and **f (urgent request)** are true → Condition 2 applies (e AND (d OR f)) → **P1**.  
- **c (no workaround)** is true but does not override Condition 2.  
- **a (service failure)** and **b (business affected)** are false, so Condition 1 (a AND b AND c) is false.  

**Unresolved Alternatives:**  
- If **a, b, and c** were all true, Condition 1 would take precedence (P0).  
- If **d (deadline)** were true, Condition 2 would still apply (P1).  

**Trajectory ID:** H12
