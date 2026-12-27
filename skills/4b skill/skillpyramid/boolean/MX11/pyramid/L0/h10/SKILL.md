---
name: MX-mx11-h10
description: |
  The email explicitly states that the sender (Yue Lin) requests immediate action (\"This is urgent. Please act immediately...\"), which triggers **f** (sender explicitly asks for urgent action). This is the first true condition in the priority evaluation.
---

The email explicitly states that the sender (Yue Lin) requests immediate action ("This is urgent. Please act immediately..."), which triggers **f** (sender explicitly asks for urgent action). This is the first true condition in the priority evaluation. 

**Skill Induction:**  
The email includes **f** (urgent request) and **b** (customer's business affected) and **c** (no workaround available). However, **f** takes precedence as the first true condition. The correct priority is **P0** due to the explicit urgent request.  

**Instance-Specific Guidance:**  
- **f** (sender asks for urgent action) directly elevates priority to **P0** when true.  
- **b** and **c** are secondary but do not override **f** in this case.  
- **d** (deadline) and **e** (executive) are irrelevant here.  

**Unresolved Alternative:**  
If **f** is not explicitly stated, **b** and **c** could push priority to **P1** or **P2**, but in this case, **f** is the decisive factor.  

**Markdown Skill:**  
```markdown  
If the sender explicitly asks for urgent action (f), prioritize as P0. Otherwise, check if the customer's business is affected (b) or no workaround is available (c), then assign P1 or P2 accordingly. Default to P3 if none apply.  
```
