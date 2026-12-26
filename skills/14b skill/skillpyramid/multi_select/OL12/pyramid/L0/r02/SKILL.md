---
name: multi-select-ol12-r02
description: |
  Provisional Skill
---

### Provisional Skill

**Supported Rules:**  
- **Relocation support (e)** is required when `support_requested` is true (observed in this case).  
- **Training schedule (c)** is required when `cohort_training` is true (observed here).  
- **Remote access (f)** is required when `normally_remote` is true (observed here).  

**Exclusions:**  
- **Referral award (x)** is not required here, as no evidence links it to the facts provided (e.g., no mention of referrals or awards in the request).  
- **Equipment handover (d)** is excluded because `company_equipment` is false.  

**Unresolved Alternatives:**  
- **Appointment (a)** and **Onboarding contact (b)** may be context-dependent but are not explicitly mandated by the given facts. Their inclusion in the draft may be optional or part of a broader policy not captured by the provided conditions.  

**Evidence:**  
- Trajectory R02 confirms that `support_requested`, `cohort_training`, and `normally_remote` are true. The task failure indicates that sections **e**, **c**, and **f** were likely missing from the draft.  

**Note:** A single example cannot establish universal rules. Alternative explanations (e.g., mandatory sections unrelated to facts) remain possible.
