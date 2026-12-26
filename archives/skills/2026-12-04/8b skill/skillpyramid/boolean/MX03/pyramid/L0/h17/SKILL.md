---
name: MX-mx03-h17
description: |
  **Skill:**
---

**Skill:**  
When an email states a deadline (d) is present, the priority is **P1**, even if the sender explicitly requests urgent action (f). This is because the condition (d OR e) is evaluated before f, and a deadline alone triggers P1.  

**Observations:**  
- **d** is true (deadline: "delivery must be completed by 09:00 on November 10").  
- **e** is false (sender is a Project Specialist, not an executive).  
- **f** is true ("This is urgent. Please act immediately..."), but **d** takes precedence in the condition order.  

**Unresolved Alternative:**  
If **d** and **f** both occur, the priority might still be P1 (as in this case), but if **e** were true (executive sender), **d** and **e** would trigger P1 via condition 2. The skill does not rule out the possibility that **f** could override **d** if conditions were reordered.  

**Instance-Specific Guidance:**  
Prioritize **P1** for emails with deadlines (d), regardless of urgency (f) or sender role (e). Deadlines alone are sufficient to trigger P1.
