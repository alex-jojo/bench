---
name: multi-select-ol11-r07
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules  
**Supported Rules:**  
1. **Section 'a' (Position & Start Date):** Always required. The trajectory includes this section once (correctly) and rewards it. The duplicate write (step 4) earns 0, confirming that duplicates are invalid.  
2. **Section 'b' (Contact Info):** Always required. The trajectory includes this section once (correctly), earning a reward.  
3. **Section 'd' (Handover Details):** Required if `company_equipment` is true. The trajectory includes this section (correctly) when `company_equipment: true`.  
4. **Section 'c' (Relocation Support):** Required if `support_requested` is true. The trajectory omits this section, but the evidence does not confirm its necessity. The policy allows for up to two attributes to determine inclusion, and `support_requested: true` could trigger it.  

**Excluded Possibility:**  
- **Section 'a' duplication:** The trajectory’s duplicate write (step 4) earns 0, proving that even correct fields in duplicate sections are invalid.  

**Unresolved Alternative:**  
- **Section 'c' inclusion:** The `support_requested: true` flag may require section 'c', but the trajectory does not include it. The policy allows for up to two attributes to determine inclusion, and `support_requested` alone could justify it. However, the absence of this section in the final draft (and the task failure) does not definitively rule it out.  

**Citation:**  
- Trajectory R07: Section 'a' is rewarded once (step 1), penalized on duplication (step 4), and section 'd' is included when `company_equipment: true`. Task failure stems from the duplicate, not missing sections.
