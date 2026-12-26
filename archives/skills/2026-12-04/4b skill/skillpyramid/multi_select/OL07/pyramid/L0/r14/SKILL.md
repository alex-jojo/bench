---
name: multi-select-ol07-r14
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Attributes**
---

**Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Attributes**  

**Supported Rules:**  
1. **Cohort Training (true):** Section `c` (training_session and training_date) is included, as cohort_training is true.  
2. **Cross-City Move (true):** Section `e` (relocation_contact and relocation_deadline) is included, as cross_city_move is true.  
3. **Support Requested (false):** Section `d` (handover_method and handover_date) is **excluded**, as support_requested is false.  
4. **Normally Remote (false):** Section `a` (position and start_date) is included, likely due to on-site employment.  
5. **Contact Information (always required):** Section `b` (contact_name and contact_email) is included, consistent with standard onboarding practices.  

**Excluded Possibility:**  
Section `d` (handover_method and handover_date) is **not included** in the final draft, despite being present in the reference. This aligns with the policy that **support_requested = false** rules out the need for handover details, even though cross_city_move is true.  

**Unresolved Alternative:**  
If **support_requested were true**, would section `d` be required? The evidence does not test this scenario, as the work order explicitly sets `support_requested = false`. Thus, the exclusion of section `d` remains unverified under different conditions.  

**Key Evidence:**  
- **Included sections (a, b, c, e):** Directly tied to attributes (cohort_training, cross_city_move, position, contact info).  
- **Excluded section (d):** Rules out inclusion due to `support_requested = false`, though cross_city_move is true.  
- **Untested case:** Whether `support_requested = true` would require section `d`, which is not observed in this trajectory.  

**Conclusion:**  
The final draft adheres to the policy by including sections based on explicit attributes (cohort_training, cross_city_move, position, contact info) and excluding section `d` due to `support_requested = false`. The exclusion of section `d` is supported by the evidence, but the policy’s handling of `support_requested = true` remains untested.
