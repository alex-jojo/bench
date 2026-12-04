---
name: multi-select-ol03-r01
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Supported Rules:**
1. **Section 'a' (Position & Start Date):** Always required.  
   - *Evidence:* Included in successful draft (R01). No flags condition this section.  
2. **Section 'b' (Contact Info):** Always required.  
   - *Evidence:* Included in successful draft (R01). No flags condition this section.  
3. **Section 'c' (Training Details):** Required if `cohort_training` is true.  
   - *Evidence:* Included in R01 (cohort_training: true). Excluded if `cohort_training` is false (untested).  
4. **Section 'd' (Handover Method & Date):** Always required.  
   - *Evidence:* Included in successful draft (R01). No flags condition this section.  
5. **Section 'f' (Access Slot):** Required if `normally_remote` is true.  
   - *Evidence:* Included in R01 (normally_remote: true). Excluded if `normally_remote` is false (untested).  

**Unresolved Alternatives:**
- **Section 'e' (Relocation Support):** Not included in R01 (cross_city_move: false, support_requested: false).  
  - *Untested Possibility:* Might be required if `cross_city_move` or `support_requested` is true.  
  - *Evidence Rules Out:* Not required when both `cross_city_move` and `support_requested` are false.  

**Exclusions:**  
- **Company Equipment (Section Unspecified):** `company_equipment` is true in R01, but no section was written for it.  
  - *Possible Explanation:* No catalog section maps to `company_equipment`, or it is handled elsewhere.  

**Note:** A single example cannot establish universal rules. Further episodes are needed to confirm conditions for sections not tested here (e.g., `company_equipment`, `cross_city_move`, `support_requested`).
