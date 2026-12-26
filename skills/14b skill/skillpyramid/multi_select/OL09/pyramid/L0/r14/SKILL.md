---
name: multi-select-ol09-r14
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules Based on Observations (R14):**  
1. **Always Required Sections:**  
   - **a (Appointment)** and **b (Onboarding contact)** are included in all cases, as they were added first and rewarded without conditional checks.  
   - **c (Training schedule)** was included despite `cohort_training = false`, suggesting it may be required for all new roles regardless of cohort attendance.  

2. **Conditional Inclusion:**  
   - **f (Remote access)** was added when `company_equipment = true`, indicating it is required if equipment is issued.  
   - **x (Referral award)** was included despite no explicit mention of referrals in the request, implying it may be a default addition or tied to unobserved factors (e.g., `support_requested = true`).  

3. **Excluded Sections:**  
   - **e (Relocation support)** was omitted even though `support_requested = true`, but `cross_city_move = false` likely excludes it (policy may require `e` only if `cross_city_move = true`).  
   - **d (Equipment handover)** was not added despite `company_equipment = true`, suggesting it may not be required in this context or depends on untested conditions.  

**Unresolved Alternatives:**  
- The inclusion of **x (Referral award)** lacks clear linkage to the provided facts (e.g., `support_requested` or `cross_city_move`).  
- The omission of **d (Equipment handover)** despite `company_equipment = true` remains unexplained by the evidence.  

**Observations:**  
- The trajectory confirms that `cross_city_move = false` excludes **e**, and `company_equipment = true` includes **f**.  
- A single example (R14) cannot establish universal rules (e.g., **c** may be required for all roles, but this is untested).  

**Actionable Insight:**  
Always include **a** and **b**. Add **f** if `company_equipment = true`. Exclude **e** if `cross_city_move = false`. Treat **c** and **x** with caution, as their inclusion may depend on untested policy rules.
