---
name: multi-select-ol06-r08
description: |
  Provisional Skill: Onboarding Section Selection Rules
---

### Provisional Skill: Onboarding Section Selection Rules  

**Supported Rules:**  
1. **Relocation Support (e):** When `support_requested` is true (as in this case), section **e** is required. The trajectory omitted this section, likely contributing to the task failure.  
2. **Equipment Handover (d):** Section **d** should not be added if `company_equipment` is false (as here). Adding it was an error.  
3. **Remote Access (f):** When `normally_remote` is true (as here), section **f** is required. Its inclusion was correct.  
4. **Training Schedule (c):** The policy does not explicitly tie this to `cohort_training` being false. Its inclusion remains untested.  

**Unresolved Alternatives:**  
- **Section e (Relocation Support):** While `support_requested` is true, the policy may or may not require section **e**. The trajectory’s omission of **e** may have caused the failure.  
- **Sections x/y (Referral Award/Anniversary Benefit):** No direct policy link to the facts provided. Their inclusion was untested and unsupported.  

**Evidence Cited:**  
- `support_requested` = true (trajectory omitted **e**).  
- `company_equipment` = false (trajectory included **d**, which is invalid).  
- `normally_remote` = true (trajectory included **f**, which is valid).  
- `cohort_training` = false (trajectory included **c**, which is untested).  

**Conclusion:** The trajectory included incorrect sections (e.g., **d**) and omitted critical ones (e.g., **e**). The policy’s ambiguity around **c**, **x**, and **y** leaves alternative explanations unresolved.
