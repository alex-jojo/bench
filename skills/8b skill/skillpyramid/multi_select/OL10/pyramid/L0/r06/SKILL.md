---
name: multi-select-ol10-r06
description: |
  Skill: Section Inclusion Rules for Onboarding Letters
---

### Skill: Section Inclusion Rules for Onboarding Letters  
**Supported Rules:**  
1. **Section "a" (Position & Start Date):** Always required.  
   - *Evidence:* Included in all successful attempts (trajectory R06).  
   - *Applicability:* Independent of flags; foundational data.  

2. **Section "b" (Contact Name & Email):** Always required.  
   - *Evidence:* Included in all successful attempts (trajectory R06).  
   - *Applicability:* Core contact information.  

3. **Section "d" (Handover Method & Date):** Required if `company_equipment` is true.  
   - *Evidence:* Included in R06 (`company_equipment` = true).  
   - *Applicability:* Equipment handover is explicitly tied to this section.  

4. **Section "f" (Access Slot):** Required if `normally_remote` is true.  
   - *Evidence:* Included in R06 (`normally_remote` = true).  
   - *Applicability:* Remote workers need access slot details.  

**Unresolved Alternatives:**  
- **Section "c" (Relocation Contact/Deadline):** Excluded due to `cross_city_move` = false and `support_requested` = false.  
  - *Evidence:* Not included in R06.  
  - *Rule:* Relocation sections are excluded unless `cross_city_move` or `support_requested` is true.  
- **Section "e" (Benefit Name):** Untested.  
  - *Evidence:* Not included in R06, but `benefit_name` exists in reference data.  
  - *Possibility:* May be required under unspecified conditions (e.g., referral codes or benefits).  

**Policy Compliance:**  
- Trajectory R06’s success validates inclusion of sections a, b, d, f under the given flags.  
- Exclusions (e.g., relocation sections) align with flag values.  
- No single example confirms or denies rules for untested sections (e.g., "e").  

**Citations:**  
- Trajectory R06: `normally_remote` = true, `company_equipment` = true, `cross_city_move` = false, `support_requested` = false.  
- Reference data includes all sections but only a, b, d, f were included in the final draft.
