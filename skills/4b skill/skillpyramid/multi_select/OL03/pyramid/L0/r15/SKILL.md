---
name: multi-select-ol03-r15
description: |
  **Provisional Skill: Onboarding Letter Sections Based on Employee Flags**
---

**Provisional Skill: Onboarding Letter Sections Based on Employee Flags**  

**Supported Rules:**  
1. **Cross-City Move (true)**: Include **relocation section (e)** with `relocation_contact` and `relocation_deadline`.  
2. **Support Requested (true)**: Include **relocation section (e)** and **access slot (f)** for coordination.  
3. **Normally Remote (true)**: Include **position (a)** and **start date (a)** for role clarity.  
4. **Contact Information (required)**: Include **contact section (b)** with `contact_name` and `contact_email`.  

**Evidence for Inclusion:**  
- **Section e** is included due to `cross_city_move: true` and `support_requested: true`, aligning with relocation requirements.  
- **Section f** is included for `access_slot` when moving cross-city, as per the reference.  
- **Section a** and **b** are required for standard onboarding, regardless of flags, as per the policy.  

**Evidence for Exclusion:**  
- **Training section (d)** is excluded because `cohort_training: false`, ruling out training details.  
- **Company equipment (c)** is excluded due to `company_equipment: false`.  
- **Handover section (g)** is not included, as `handover_method` and `handover_date` are not explicitly required in the policy for this flag combination.  

**Unresolved Alternatives:**  
- **Handover section (g)**: Could be required for cross-city moves, but the draft omits it. The evidence does not confirm whether `handover_method` is universally required when `cross_city_move: true`.  
- **Benefit section (h)**: The reference includes `benefit_name`, but its inclusion depends on untested policies (e.g., whether benefits are tied to relocation support).  

**Applicability Notes:**  
- The draft correctly includes sections based on explicit flags (`cross_city_move`, `support_requested`, `normally_remote`) but does not address all possible attributes (e.g., `company_equipment`).  
- **Section d (training)** is excluded definitively due to `cohort_training: false`, but **section g (handover)** remains ambiguous without explicit policy rules.  

**Trajectory ID:** R15  
**Observation Cite:** Steps 1–4 (sections a, b, e, f) were rewarded, confirming their inclusion. Final submission (step 5) validated correctness.
