---
name: MX-mx01-h17
description: |
  **Skill:**
---

**Skill:**  
When the email indicates the customer's business is affected (b) or no workaround is available (c), assign **P1**. If a service failure (a) or deadline (d) is present, assign **P0**. If the sender is an executive (e) or urgent request (f) is explicitly stated, assign **P2** only if the prior conditions (a, b, c, d) are false.  

**Observations:**  
- The email explicitly states the customer's work is blocked (b) and no workaround exists (c), triggering **P1**.  
- The sender is an executive (e), and the email requests urgent action (f), but these facts are evaluated only if earlier conditions (a, b, c, d) are false. Since b and c are true, **P1** overrides the executive/urgent request (e/f) condition.  
- The absence of a service failure (a) or deadline (d) means the default (P3) is not applied.  

**Unresolved Alternative:**  
If both (b/c) and (e/f) are true, the priority depends on the order of conditions. Here, (b/c) takes precedence, but if conditions were reordered, (e/f) might influence the outcome.  

**Guidance:**  
Prioritize based on the first true condition in the order: (a/d) → (b/c) → (e/f). Always check for service failure or deadlines first, as they are the most urgent.
