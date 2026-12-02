---
name: multi-select-ol12-r09
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory establishes that the onboarding letter includes sections **a, b, c, e, f** based on the work order's attributes. Key rules derived from the evidence:  
- **Cohort training (true)** → Section **c** (training details) is included.  
- **Support requested (true)** → Section **e** (relocation contact/deadline) is included.  
- **Cross-city move (false)** → Sections related to moving (e.g., **d** for handover method) are excluded.  
- **Normally remote (true)** and **company equipment (false)** do not directly influence section inclusion in this case.  

**Unresolved alternatives:**  
- The policy does not explicitly require section **g** (benefits) when `support_requested` is true. The reference includes `benefit_name`, but the final draft omits it, suggesting it is not required under these conditions.  
- Section **d** (handover method) is excluded despite being present in the reference, likely due to `cross_city_move` being false. However, the policy does not specify whether `handover_method` is required in non-cross-city scenarios, leaving this untested.  

**Applicability:**  
- **Included sections** (a, b, c, e, f) are correctly populated with fields from the work order.  
- **Excluded sections** (d, g, h) are not required based on the attributes, aligning with the fixed policy.  

**Conclusion:**  
The letter adheres to the policy by including sections tied to `cohort_training` and `support_requested`, while excluding sections dependent on `cross_city_move`. Unresolved cases involve sections not explicitly tied to the given attributes.
