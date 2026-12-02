

### Reusable Skill for Onboarding Letter Preparation

**Supported Rules:**
1. **Section A (Position & Start Date):** Always required.  
   - *Applicability:* All trajectories include section A.  
   - *Evidence:* R01–R20 consistently include section A.

2. **Section B (Contact Name & Email):** Always required.  
   - *Applicability:* All trajectories include section B.  
   - *Evidence:* R01–R20 consistently include section B.

3. **Section C (Training Session & Date):** Required if `cohort_training` is true.  
   - *Applicability:* Only when `cohort_training` is true.  
   - *Evidence:* R03, R07, R12, R17 include section C when `cohort_training` is true. R02, R08, R10, R14, R15, R18 exclude it when `cohort_training` is false.

4. **Section D (Handover Method & Date):** Required if `company_equipment` is true.  
   - *Applicability:* Only when `company_equipment` is true.  
   - *Evidence:* R03, R07, R11, R12 include section D when `company_equipment` is true. R02, R08, R10, R14, R15, R18 exclude it when `company_equipment` is false.

5. **Section E (Relocation Contact & Deadline):** Required if `cross_city_move` and `support_requested` are both true.  
   - *Applicability:* Only when both flags are true.  
   - *Evidence:* R07, R09, R18 include section E when `cross_city_move` and `support_requested` are true. R03, R05, R10 exclude it when either flag is false.

6. **Section F (Access Slot):** Required if `normally_remote` is true.  
   - *Applicability:* Only when `normally_remote` is true.  
   - *Evidence:* R07, R08, R10, R11, R12, R14, R15, R17 include section F when `normally_remote` is true. R03, R05, R18 exclude it when `normally_remote` is false.

**Unresolved Cases:**
- **Section Y (Benefit Name):** Included in R05 and R18, but no consistent flag-based rule. May depend on specific benefit names or other factors not captured by the flags.  
- **Section X (Referral Code):** Included in R02 and R06, but no clear flag-based rule. May require additional conditions or exceptions.

**Skill Summary:**  
The skill determines required sections based on the employee's attributes, prioritizing consistency across trajectories. Sections A and B are always included, while sections C–F depend on specific flag combinations. Unresolved cases (Y and X) require further analysis or contextual rules.