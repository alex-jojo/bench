---
name: MX-mx10-h17
description: |
  The email's priority was determined by the conditions **c (no workaround)** and **e (sender is an executive)**, which together trigger **P2**. The three conditions evaluated in order are:
---

The email's priority was determined by the conditions **c (no workaround)** and **e (sender is an executive)**, which together trigger **P2**. The three conditions evaluated in order are:

1. **a (service failure)**: False (service is running normally).  
2. **b (customer's business affected)**: True (work blocked), but this is overridden by **c** and **e**.  
3. **c (no workaround)**: True (no workaround available), and **e (sender is executive)**: True (Yue Lin is an executive).  

The conditions are structured such that **c AND e** (no workaround + executive sender) directly map to **P2**, overriding earlier conditions.  

**Skill:**  
If an email has **no workaround** and the **sender is an executive**, prioritize **P2**. Unresolved alternatives: If **b (customer's business affected)** is also true, it could conflict with **c AND e**, but the example shows **P2** is correct in this case.  

**Instance-specific guidance:**  
- **c AND e** takes precedence over **b** in this context.  
- **d (deadline)** and **f (urgent request)** are not applicable here.  

**Markdown Skill:**  
If the email contains **no workaround** and the **sender is an executive**, assign **P2**.
