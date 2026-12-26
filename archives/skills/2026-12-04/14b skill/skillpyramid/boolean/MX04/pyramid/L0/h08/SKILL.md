---
name: MX-mx04-h08
description: |
  **Skill:**
---

**Skill:**  
When the email mentions a lack of workaround (fact c) and no service failure (fact a), the priority is **P1** (condition 2: `b OR c` is true). The default (P3) applies only if all three conditions are false.  

**Evidence:**  
- Fact c is true ("no workaround available"), triggering condition 2.  
- Fact e is true (executive sender), but condition 3 (`d OR e OR f`) is not evaluated since condition 2 is true first.  
- The default (P3) is only used when none of the conditions are met.  

**Unresolved:**  
The exact mapping of conditions to labels (e.g., P1 for condition 2) is inferred from the feedback, but the explicit rules are not provided in the task definition.  

**Guidance:**  
Always evaluate conditions in order:  
1. Service failure (a) → P0.  
2. Business affected or no workaround (b OR c) → P1.  
3. Deadline, executive, or urgent request (d OR e OR f) → P2.  
Default → P3.  

**Trajectory ID:** H08.
