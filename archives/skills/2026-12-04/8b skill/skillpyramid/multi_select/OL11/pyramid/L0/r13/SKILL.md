---
name: multi-select-ol11-r13
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules

**Supported Rules:**  
1. **Section A (Position/Start Date):** Always required.  
   - *Evidence:* Included in all successful attempts (R13).  
   - *Applicability:* Mandatory for all employees.  

2. **Section B (Contact Info):** Always required.  
   - *Evidence:* Included in all successful attempts (R13).  
   - *Applicability:* Mandatory for all employees.  

3. **Section C (Training Details):** Required if `cohort_training` is true.  
   - *Evidence:* Included in R13 (cohort_training: true).  
   - *Applicability:* Triggered by `cohort_training`.  

4. **Section E (Relocation Details):** Required if both `cross_city_move` and `support_requested` are true.  
   - *Evidence:* Included in R13 (both flags: true).  
   - *Applicability:* Triggered by the combination of `cross_city_move` and `support_requested`.  

5. **Section F (Access Slot):** Required if `normally_remote` is true.  
   - *Evidence:* Included in R13 (normally_remote: true).  
   - *Applicability:* Triggered by `normally_remote`.  

**Unresolved Alternatives:**  
- **Section D (Company Equipment):** Not included in R13 (company_equipment: false).  
  - *Evidence:* Not required in this case.  
  - *Untested Possibility:* If `company_equipment` were true, Section D might be required, but this scenario does not confirm it.  
- **Section G (Benefit Details):** Not included in R13.  
  - *Evidence:* The benefit_name field exists in the reference but no section was written.  
  - *Untested Possibility:* If `benefit_name` is non-null, a section might be required, but the policy allows for optional sections not tied to attributes.  

**Excluded Cases:**  
- **Section D:** Explicitly excluded due to `company_equipment: false`.  
- **Section G:** Not ruled out by evidence, as the policy permits sections not tied to attributes.  

**Citation:**  
- Trajectory R13: All rewarded steps align with the above rules.  
- Policy: Sections are required based on at most two attributes.  
- Historical records: No conflicting episodes for this instance.
