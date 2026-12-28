---
name: MX-mx04-h16
description: |
  **Skill Induction:**
---

**Skill Induction:**  
The email includes a deadline (d) and no workaround (c), but the sender is an executive (e) and explicitly requests adherence to the usual schedule (f is false). The three conditions are evaluated in order: **d (deadline) is true**, so the priority is determined by the deadline, which maps to **P0**.  

**Observations:**  
- **d** (deadline) is true.  
- **e** (executive) is true, but not the first condition.  
- **c** (no workaround) is true but not the first condition.  

**Unresolved Alternative:**  
If the first condition were **e (executive)**, it might also trigger P0, but the deadline (d) takes precedence in the ordered conditions.  

**Instance-Specific Guidance:**  
- **Deadline (d)** is the first true condition, overriding other factors like executive status (e) or no workaround (c).  
- **f (explicit urgent request)** is false due to the "usual schedule" instruction.  

**Skill:**  
If the email states a deadline (d) is true, prioritize **P0**. If no deadline, check for executive status (e) or no workaround (c) in order. Default to P3 if none apply.
