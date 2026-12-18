---
name: MX-mx08-h06
description: |
  **Skill:**
---

**Skill:**  
If the customer's business is affected (b = true), then the priority is **P0**. This overrides other conditions (e.g., deadlines or urgency requests) because condition 1 (a OR b OR c) is evaluated first.  

**Observations:**  
- In H06, the email explicitly states the customer's work is blocked (b = true), triggering **P0**.  
- The submitted label **P3** was incorrect, as the priority should be **P0** due to the customer's business being affected.  
- While the email includes a deadline (d = true) and urgency (f = true), these are secondary to condition 1, which takes precedence.  

**Unresolved Alternative:**  
If the customer's business is affected but a workaround exists (c = true), does the presence of a workaround negate the urgency? The current policy treats (a OR b OR c) as a single condition, so c being true does not override b. However, this could be a point for further clarification.  

**Guidance:**  
Prioritize **P0** when the customer's business is blocked (b = true), regardless of deadlines or workaround availability. Use **P1** only if no higher-priority conditions apply and urgency (f = true) or deadlines (d = true) are explicitly stated.
