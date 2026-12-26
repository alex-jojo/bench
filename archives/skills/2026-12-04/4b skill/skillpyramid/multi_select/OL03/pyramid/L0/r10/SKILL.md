---
name: multi-select-ol03-r10
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The observations establish that **cross_city_move** (true) and **support_requested** (false) together **exclude** the inclusion of a relocation-related section (e.g., "relocation_contact" or "relocation_deadline") in the onboarding letter. This is evidenced by the final draft omitting such fields despite the cross-city move, as the policy appears to require relocation support only when **support_requested** is true.  

**Supported Rules:**  
1. **Cohort Training Section (a):** Required when **cohort_training** is true (as in this case).  
2. **Contact Information Section (b):** Always required, as it contains universal fields like "contact_name" and "contact_email".  
3. **Training Session Section (c):** Required when **cohort_training** is true (as in this case).  
4. **Relocation Section:** Excluded when **cross_city_move** is true **and** **support_requested** is false, even though the employee is moving across cities.  

**Untested Possibility:**  
A potential unresolved case is whether **cross_city_move** alone (without **support_requested**) might still necessitate a relocation section. The current evidence rules out this scenario, but the policy’s dependency on **support_requested** remains unchallenged here.  

**Alternative Explanation:**  
The absence of a relocation section could also stem from the **company_equipment** flag (false) or other unobserved attributes, but the trajectory confirms that **support_requested** is the decisive factor in this context.
