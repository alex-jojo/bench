

### Reusable Skill for Onboarding Letter Preparation

**Supported Rules:**
1. **Section a (Position & Start Date):** Always required.  
   - *Applicability:* Mandatory for all employees.  
   - *Evidence:* Present in all successful and unsuccessful episodes (R01–R20).

2. **Section b (Contact Name & Email):** Always required.  
   - *Applicability:* Mandatory for all employees.  
   - *Evidence:* Present in all episodes, even when other sections are omitted (e.g., R05).

3. **Section c (Training Session & Date):** Required if `cohort_training` is true.  
   - *Applicability:* Conditional on training attendance.  
   - *Evidence:* Included in R01, R03, R04, R07, R09, R10, R14, R16, R17, R19, R20 (all with `cohort_training: true`). Excluded when `cohort_training: false` (e.g., R05, R07).

4. **Section d (Handover Method & Date):** Required if `company_equipment` is true.  
   - *Applicability:* Conditional on equipment issuance.  
   - *Evidence:* Included in R01, R03, R04, R07, R12, R15, R16, R17, R18 (all with `company_equipment: true`). Excluded when `company_equipment: false` (e.g., R02, R05).

5. **Section e (Relocation Contact & Deadline):** Required if `cross_city_move` is true **or** `support_requested` is true.  
   - *Applicability:* Conditional on relocation or support needs.  
   - *Evidence:* Included in R01–R03, R05, R07–R08, R10–R14, R16–R18, R19–R20 (all with `cross_city_move: true` or `support_requested: true`). Excluded when both flags are false (e.g., R13).

6. **Section f (Access Slot):** Always required.  
   - *Applicability:* Mandatory regardless of attributes.  
   - *Evidence:* Present in all successful episodes (R01–R20). Missing in some unsuccessful cases (e.g., R05) due to user error, not policy.

**Unresolved Alternatives:**  
- **Section x (Referral Code):** Included inconsistently (e.g., R02, R06, R10, R14). No clear rule for inclusion; likely not required.  
- **Section f:** While always present in successful episodes, its absence in some unsuccessful cases (e.g., R05) suggests potential user error rather than a policy exception.

**Policy Summary:**  
The onboarding letter must include sections **a**, **b**, and **f** always. Sections **c** and **d** depend on `cohort_training` and `company_equipment`, respectively. Section **e** is required when either `cross_city_move` or `support_requested` is true. Section **x** is not required.