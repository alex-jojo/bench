---
name: MX-mx08-h11
description: |
  **Skill:**
---

**Skill:**  
If a deadline (d) is explicitly stated in the email, prioritize it as **P1** regardless of other conditions (e.g., sender being an executive or urgent request). This overrides conditions related to urgency (f) or executive status (e) due to the ordered evaluation of conditions.  

**Observations:**  
- **Condition 2 (d)** is true: The email states a deadline ("delivery must be completed by 09:00 on November 10").  
- **Condition 1 (a, b, c)** is false: While a service failure (a) is reported, the customer’s business is unaffected (¬b), so the trio fails.  
- **Condition 3 (e OR f)** is true: The sender is an executive (e), and the email explicitly requests urgent action (f). However, since **d** is checked first, it takes precedence.  

**Unresolved Alternative:**  
If the deadline (d) were absent, the executive status (e) or urgent request (f) would trigger **P2**, but this case prioritizes **P1** due to the stated deadline.  

**Instance-Specific Guidance:**  
Always check for deadlines (d) first. Even if other urgent factors (e/f) are present, a stated deadline elevates the priority to **P1**.
