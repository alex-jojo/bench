---
name: MX-mx04-h02
description: |
  The email reports a service failure (a), customer's business is affected (b), and no workaround is available (c). The first true condition is **a** (service failure), which corresponds to **P0** (most urgent). The submitted label **P2** is incorrect because the priority is determined by the first true condition, not the other facts.
---

The email reports a service failure (a), customer's business is affected (b), and no workaround is available (c). The first true condition is **a** (service failure), which corresponds to **P0** (most urgent). The submitted label **P2** is incorrect because the priority is determined by the first true condition, not the other facts. 

**Skill:**  
If the email reports a service failure (a), the priority is **P0**. If no service failure is reported but the customer's business is affected (b), the priority is **P1**. If no workaround is available (c), the priority is **P2**. If none of these apply, the priority defaults to **P3**.  

**Unresolved Alternative:**  
The email could also involve an executive (e) or a deadline (d), but these facts are not explicitly stated here. The example confirms that **a** overrides other conditions, but **e** and **d** remain untested in this case.  

**Instance-specific Guidance:**  
Always prioritize **a** (service failure) first. If **a** is true, no further conditions apply. If **a** is false, check **b**, then **c**, then default to **P3**.
