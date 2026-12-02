

### Reusable Skill for Onboarding Letter Preparation

**Rules for Section Inclusion:**

1. **Always Required Sections:**
   - **Section a** (position, start_date): Always required.  
     *Evidence:* All successful cases (e.g., R01, R08, R09, R10, R12, R18, R20) include section `a`.  
   - **Section b** (contact_name, contact_email): Always required.  
     *Evidence:* All successful cases (R01, R08, R09, R10, R12, R18, R20) include section `b`.

2. **Conditional Sections:**
   - **Section c** (training_session, training_date): Required **only if** `cohort_training` is **true**.  
     *Evidence:*  
     - R01 (cohort_training: true) includes `c`.  
     - R02 (cohort_training: true) includes `c`.  
     - R05 (cohort_training: true) includes `c`.  
     - R08 (cohort_training: true) includes `c`.  
     - R13 (cohort_training: true) includes `c`.  
     - R18 (cohort_training: true) includes `c`.  
     - Cases with `cohort_training: false` (e.g., R09, R10) exclude `c`.  

   - **Section e** (relocation_contact, relocation_deadline): Required **only if** `support_requested` is **true**.  
     *Evidence:*  
     - R02 (support_requested: true) includes `e`.  
     - R05 (support_requested: true) includes `e`.  
     - R12 (support_requested: true) includes `e`.  
     - R15 (support_requested: true) includes `e`.  
     - Cases with `support_requested: false` (e.g., R01, R03) exclude `e`.  

3. **Unresolved Cases:**
   - **Section d** (handover_method, handover_date):  
     *Observations:* Inconsistent inclusion.  
     - Included in most cases (e.g., R01, R02, R03, R04, R08, R10, R12, R14, R16, R17, R18, R20), even when `company_equipment: false` or `cross_city_move: false`.  
     - Excluded in R12 (company_equipment: false, cross_city_move: false) and R09 (company_equipment: true, cross_city_move: true).  
     *Conclusion:* No clear rule yet. Further analysis needed to determine if `d` depends on `company_equipment`, `cross_city_move`, or other flags.

   - **Section f** (access_slot):  
     *Observations:* Inconsistent inclusion.  
     - Included in most cases where `normally_remote: true` (e.g., R01, R02, R03, R04, R05, R06, R11, R12, R15, R18).  
     - Excluded in R09 (normally_remote: false) and R16 (normally_remote: true, but access_slot date was incorrect).  
     *Conclusion:* Likely required when `normally_remote: true`, but exceptions exist (e.g., R09). Further analysis needed.

---

**Action Plan:**  
- **Always include sections `a` and `b`.**  
- **Include `c` if `cohort_training` is true.**  
- **Include `e` if `support_requested` is true.**  
- **For `d` and `f`, verify based on unresolved patterns or reference material.**  

**Unresolved Alternatives:**  
- Section `d` and `f` may depend on flags not yet fully mapped (e.g., `company_equipment`, `cross_city_move`, or `normally_remote`).  
- Further data or clarification is needed to confirm rules for `d` and `f`.