---
name: MX-mx06-h17
description: |
  **Skill:**
---

**Skill:**  
If the email includes a deadline (d) **and** the sender is an executive (e), the priority is **P2**.  

**Explanation:**  
- **Condition 1 (a):** False (service is running normally).  
- **Condition 2 (b OR c):** False (customer is unaffected, workaround is available).  
- **Condition 3 (d AND e):** True (deadline and executive sender).  
- **Default (P3):** Not triggered.  

**Unresolved Alternative:**  
If the sender is not an executive (e) but the email includes a deadline (d), the priority would depend on other conditions (e.g., if d is true and e is false, the priority might be P1 or P3).  

**Instance-Specific Guidance:**  
In this case, the combination of a deadline and an executive sender directly maps to **P2**.
