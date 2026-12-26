

### Reusable Skill for Onboarding Letter Preparation

**Rule Set:**
1. **Always Include Sections a and b**  
   - **Section a** (position and start date) and **section b** (contact info) are **required in all cases**.  
   - *Evidence*: All successful attempts (e.g., R01, R04, R07, R08, R15, R16, R20) included sections a and b, even when other conditions varied.

2. **Include Section e (Relocation Contact/Deadline) When Support is Requested or Cross-City Move is True**  
   - **Section e** is required if `support_requested` is true or `cross_city_move` is true.  
   - *Evidence*:  
     - R01 (support_requested: true, cross_city_move: true) → included e.  
     - R02 (cross_city_move: true, support_requested: false) → included e (task failed due to unrelated errors).  
     - R08 (support_requested: true, cross_city_move: false) → included e.  
     - R15 (support_requested: true, cross_city_move: true) → included e.  

3. **Include Section f (Access Slot) When Access Slot is Present in the Reference**  
   - **Section f** is required if the `access_slot` field exists in the reference.  
   - *Evidence*: All successful attempts with a valid `access_slot` included f (e.g., R01, R04, R15).  

4. **Include Section d (Handover Method/Date) When Company Equipment is Issued**  
   - **Section d** is required if `company_equipment` is true.  
   - *Evidence*:  
     - R01 (company_equipment: true) → included d.  
     - R02 (company_equipment: false) → included d (but task failed due to unrelated errors).  
     - R04 (company_equipment: true) → included d.  

5. **Include Section c (Training Session/Date) When Cohort Training is True**  
   - **Section c** is required if `cohort_training` is true.  
   - *Evidence*:  
     - R03 (cohort_training: true) → included c (task failed due to duplicate section a).  
     - R04 (cohort_training: true) → included c.  
     - R09 (cohort_training: true) → included c.  

6. **Exclude Section x (Referral Code) Unless Required by Unobserved Conditions**  
   - **Section x** is **not required** in successful cases.  
   - *Evidence*: Attempts that included x (e.g., R02, R06, R10, R14) resulted in task failure, suggesting x is not part of the required sections.  

**Unresolved Alternatives:**  
- **Section d** inclusion when `company_equipment` is false (e.g., R02) may depend on other factors not captured in the flags.  
- **Section e** inclusion when `cross_city_move` is false but `support_requested` is true (e.g., R08) aligns with the rule, but its presence in cases where both are false (e.g., R03) remains unexplained.  

**Action Plan:**  
- Write sections a and b always.  
- Write sections d, e, f, and c based on the flags (`company_equipment`, `cross_city_move`, `support_requested`, `cohort_training`).  
- Avoid writing section x unless explicitly required by unobserved conditions.