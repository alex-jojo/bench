---
name: MX-mx08-h20
description: |
  **Skill:**
---

**Skill:**  
If the email reports a service failure (a), the priority is **P0**. Other conditions (e.g., customer impact, deadline) are secondary when a is true. The presence of a deadline (d) or customer blockage (b) does not override a service failure.  

**Observations:**  
- **a** is true (service failure reported).  
- **b** (customer impact) and **c** (no workaround) are also true but are irrelevant once **a** is satisfied.  
- **d** (deadline) is true but does not affect priority since **a** takes precedence.  
- **e** (sender is executive) and **f** (urgent request) are false.  

**Unresolved Alternative:**  
If the deadline (d) were the first true condition, it might map to a different priority (e.g., P1 or P2), but **a** overrides it. The skill assumes **a** directly triggers **P0**, as per the priority rules.  

**Instance Guidance:**  
Prioritize **P0** for any email reporting a service failure (a), regardless of other factors. The deadline (d) or customer impact (b) are supplementary but do not alter the priority when **a** is true.
