---
name: multi-select-ol01-r13
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**  
- **Section `a` (Appointment):** Required when the employee has a defined start date (e.g., "starts on 2027-08-23"). The reward for adding `a` confirms its necessity in this case.  
- **Section `c` (Training schedule):** Required if `cohort_training` is true (as stated in the request). The initial reward for `c` suggests it was a correct inclusion.  
- **Section `d` (Equipment handover):** Required if `company_equipment` is true (explicitly stated in the request).  

**Excluded Sections:**  
- **Sections `x` (Referral award) and `y` (Anniversary benefit):** These were added but are unrelated to the facts provided (no mention of referrals or anniversaries). The task failure confirms these were unnecessary.  

**Unresolved Cases:**  
- **Section `f` (Remote access):** Added in the example but unclear if required. While `normally_remote` is false, the policy explicitly warns against assuming section requirements based on names. No evidence directly links `f` to the facts (e.g., `cross_city_move` or `company_equipment`). This remains untested and may depend on unstated conditions.  

**Citations:**  
- Trajectory `R13` shows that adding `x` and `y` led to task failure, ruling them out.  
- The reward for `a` and `c` confirms their inclusion, while `d`’s reward of 0 suggests ambiguity (but `company_equipment` is true, so it may still be required).  
- Section `f`’s inclusion remains unresolved due to lack of explicit policy linkage.  

**Applicability:**  
Always include `a`, `c`, and `d` when the employee has a start date, attends cohort training, and receives company equipment. Avoid `x` and `y` unless explicitly stated. Treat `f` with caution—test only if remote access is explicitly required by policy or additional facts.
