---
name: MX-mx05-h14
description: |
  **Skill:**
---

**Skill:**  
When the sender is an executive (e), and the email includes a deadline (d) but no service failure (a) or business impact (b), the priority is determined by the deadline and the sender's status. If the email explicitly requests urgent action (f), it escalates to P0; otherwise, it defaults to P1.  

**Observations:**  
- **e (executive sender)** and **d (deadline)** are true.  
- **a (service failure)** and **b (business impact)** are false.  
- **f (urgent request)** is false (explicit instruction to follow usual schedule).  

**Evidence Rules Out:**  
- P3 (default) is incorrect because the presence of **e** and **d** triggers a higher priority.  
- P0 is not confirmed, as **f** is false.  

**Unresolved Alternatives:**  
- The exact mapping of conditions to labels (e.g., whether **d** alone triggers P1 or requires **e**) remains unclear.  

**Guidance:**  
If **e** (executive) and **d** (deadline) are both true, assign **P1** unless **f** (urgent request) is explicitly stated.  

**Cited Trajectory:** H14.
