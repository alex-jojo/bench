---
name: multi-select-ol12-r07
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**
- **Section 'd' (Equipment handover)** is required when `company_equipment` is true (evidence: included in the request, trajectory ID R07).  
- **Section 'e' (Relocation support)** is required when `support_requested` is true (evidence: explicitly stated in the request, trajectory ID R07).  
- **Section 'a' (Appointment)** is likely always required for onboarding (trajectory ID R07, reward 1 for adding 'a').  

**Excluded Alternatives:**  
- **Sections 'c' (Training schedule)** and **'f' (Remote access)** are not required when `cohort_training` is false and `normally_remote` is false, respectively (trajectory ID R07, reward 0 for 'c' and 'f').  
- **Sections 'x' (Referral award)** and **'y' (Anniversary benefit)** are unrelated to the given facts (no evidence supports their inclusion, trajectory ID R07, reward 1 for 'x' and 'y' but task failure).  

**Unresolved Cases:**  
- **Section 'b' (Onboarding contact)** may be required for all onboarding tasks but was not tested in this trajectory (no reward or exclusion observed).  

**Conclusion:**  
Add sections **a**, **d**, and **e** based on the facts. Avoid **c**, **f**, **x**, and **y** unless additional policy rules apply. Verify **b** independently if task success remains unachieved.
