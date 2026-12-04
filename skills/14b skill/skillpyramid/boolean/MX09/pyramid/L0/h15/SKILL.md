---
name: MX-mx09-h15
description: |
  **Skill:**
---

**Skill:**  
When evaluating email priority, prioritize **deadlines (d)** or **executive involvement (e)** as **P1**, unless a **service failure with no workaround (a AND c)** triggers **P0**. If the sender requests urgency (f), escalate to **P2**. Default to **P3** otherwise.  

**Observations from H15:**  
- **d (deadline)** and **e (executive)** are true, triggering **P1**.  
- **a (service failure)** is false, **c (no workaround)** is false, and **f (urgent request)** is false, ruling out **P0** and **P2**.  
- Unresolved: Whether **d** alone (without **e**) would still trigger **P1**.  

**Future Guidance:**  
- Confirm if **d** or **e** alone is sufficient for **P1**.  
- Test if **f** overrides **d** or **e** when true.
