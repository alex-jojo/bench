---
name: MX-mx04-h03
description: |
  **Skill:**
---

**Skill:**  
If an email includes both customer business impact (b) and no workaround (c), or explicitly states a deadline (d), it maps to **P1**. Explicit urgent requests (f) or executive senders (e) only override if earlier conditions (a, b/c/d) are unmet.  

**Observations:**  
- Condition 2 ((b AND c) OR d) was true: customer work is blocked (b), no workaround (c), and a deadline (d) exists.  
- Condition 3 (e OR f) was also true (f: "This is urgent"), but since Condition 2 was met first, it did not override.  

**Unresolved Alternative:**  
If (b AND c) OR d is false but f is true, the priority would default to **P2**. However, in this case, Condition 2 was met, so **P1** was correctly assigned.  

**Guidance:**  
Prioritize **P1** when business impact, no workaround, or deadlines are explicitly stated. Explicit urgency (f) only elevates priority if earlier conditions are unmet.
