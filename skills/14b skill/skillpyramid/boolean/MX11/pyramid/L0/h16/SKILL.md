---
name: MX-mx11-h16
description: |
  **Skill for Future Cases:**
---

**Skill for Future Cases:**

- **Observation:** When an email includes a confirmed customer business blockage (`b`) and a stated deadline (`d`), even without a service failure (`a`) or explicit urgency request (`f`), the priority is **P1** (not P3).  
- **Evidence:** In `H16`, `b` and `d` are explicitly true, triggering **Condition 2** (`b AND d`) and assigning **P1**. The sender being an executive (`e`) is irrelevant here because Condition 2 takes precedence.  
- **Unresolved Alternative:** If `b` or `d` were false, the priority would default to P3.  

**Instance-Specific Guidance:**  
Always check for `b` (business impact) and `d` (deadline) first. If both are true, assign **P1** regardless of other factors like sender role (`e`) or workaround availability (`c`).
