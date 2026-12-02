---
name: MX-mx10-h11
description: |
  **Skill:**
---

**Skill:**  
If an email reports a service failure (a) and the customer's business is affected (b), or a deadline is stated (d), assign **P0**. If the sender is an executive (e) or there is an explicit urgent request (f), assign **P1**. If no workaround is available (c), assign **P2**. Default to **P3**.  

**Observations:**  
- **Condition 1** (a AND b) OR d is true: The email reports a service failure (a), the customer's work is blocked (b), and a deadline is stated (d).  
- **Condition 2** (e OR f) is also true: The sender is an executive (e) and explicitly requests urgent action (f), but **Condition 1 takes precedence**.  
- **Condition 3** (c) is false: A workaround is available.  

**Unresolved Alternative:**  
If multiple conditions apply (e.g., both a deadline and an executive sender), the priority is determined by the first true condition. This case confirms that **Condition 1** (service failure + business impact) overrides **Condition 2** (executive sender/urgent request).  

**Instance-Specific Guidance:**  
Prioritize **P0** when service failure and customer impact are confirmed, even if deadlines or urgency are mentioned.
