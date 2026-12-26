---
name: multi-select-ol09-r08
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
When `support_requested` is **true**, include **section e** ("Relocation support"). When `cohort_training` is **true**, include **section c** ("Training schedule"). Exclude **section x** ("Referral award") unless explicitly indicated by the request.  

**Observations from Trajectory R08:**  
- The employee requested relocation support (`support_requested = true`), but **section e** was not added. This omission likely caused task failure.  
- The employee will attend cohort training (`cohort_training = true`), but **section c** ("Training schedule") was not added. This may have also contributed to failure.  
- **Section x** ("Referral award") was added, but the request contained no indication of a referral, making this an untested and likely incorrect inclusion.  

**Unresolved Alternatives:**  
- The policy may require additional sections (e.g., `d` for equipment handover if `company_equipment` were true, but it was false here).  
- The exact mapping between facts and sections (e.g., whether `normally_remote` affects `f` ["Remote access"]) remains unspecified in the reference material.  

**Cited Trajectory:**  
- Trajectory R08 failed because required sections (`c`, `e`) were missing, and an irrelevant section (`x`) was added.
