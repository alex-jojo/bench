---
name: MX-mx06-h07
description: |
  **Skill Induction for Priority Labeling**
---

**Skill Induction for Priority Labeling**  
**Observation:** When an email contains facts **e (sender is an executive)** or **f (explicit urgent request)**, and **a (service failure)** is false, the priority is **P2**. This is supported by trajectory **H07**, where **e** and **f** were true, and the correct label was **P2**.  

**Unresolved Alternatives:**  
- The mapping of **d (deadline)** to priority (e.g., P1) remains untested in this case.  
- The role of **c (no workaround)** or **b (business affected)** in priority determination is not confirmed here.  

**Instance-Specific Guidance:**  
- **P2** is assigned if **e OR f** is true, even if **d** is also true (as in H07).  
- **P0** is reserved for **a (service failure)**.  
- **P1** and **P3** require further testing with other conditions.
