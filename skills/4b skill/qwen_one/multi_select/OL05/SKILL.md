

**Skill: Onboarding Letter Section Inclusion Rules**  
Based on historical trajectories, the following rules determine which sections to include in the onboarding letter:  

1. **Always Include**:  
   - **Section a** (Position and Start Date): Required in all cases.  
   - **Section b** (Contact Name and Email): Required in all cases.  

2. **Conditional Inclusions**:  
   - **Section f** (Access Slot): Include if the reference contains an `access_slot` field.  
   - **Section d** (Handover Method): Include if `cross_city_move` is true.  
   - **Section c** (Training Session/Date): Include if `cohort_training` is true.  
   - **Section e** (Relocation Contact/Deadline): Include if `support_requested` is true **and** `cross_city_move` is true.  
   - **Section x** (Referral Code): Include if `support_requested` is true **and** `referral_code` is present in the reference.  
   - **Section y** (Benefit Name): Include if `benefit_name` is present in the reference (note: some cases may conflict with other sections, e.g., R13).  

3. **Unresolved Alternatives**:  
   - **Section y** (Benefit Name) may conflict with **Section x** (Referral Code) in cases where both are present (e.g., R13).  
   - **Section d** (Handover Method) may be included even when `cross_city_move` is false (e.g., R01, R04), but this is inconsistent and requires further validation.  

**Key Observations**:  
- **Section f** (Access Slot) is consistently included when present, but errors occur if the date is incorrect (e.g., R20).  
- **Section e** (Relocation Contact/Deadline) is only included when `support_requested` and `cross_city_move` are both true.  
- **Section x** (Referral Code) is included when `support_requested` is true, but some cases (e.g., R13) may prioritize other sections.  

**Policy**:  
- Always include **a** and **b**.  
- Use the above conditions to determine other sections.  
- Resolve conflicts by prioritizing fields explicitly required by the reference (e.g., `referral_code` over `y`).  

This skill ensures the letter includes all required sections based on the employee’s work order flags and reference data, while accounting for inconsistencies and unresolved alternatives.