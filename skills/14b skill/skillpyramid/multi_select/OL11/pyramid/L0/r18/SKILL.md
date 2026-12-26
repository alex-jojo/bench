---
name: multi-select-ol11-r18
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
- **Training schedule (c)** is required when `cohort_training` is true.  
- **Equipment handover (d)** is required when `company_equipment` is true.  
- **Relocation support (e)** is required when `support_requested` is true, regardless of `cross_city_move`.  
- **Appointment (a)** is required for new hires (implied by the task context).  

**Observations:**  
- In trajectory **R18**, `cohort_training` (true) → added **c** (rewarded once).  
- `company_equipment` (true) → **d** was omitted (task failed).  
- `support_requested` (true) → **e** was added (rewarded).  
- **a** was added (rewarded), likely required for new roles.  

**Unresolved Alternatives:**  
- **Referral award (x)** was added but lacks factual basis (no mention of referrals in the request). The evidence rules this out.  
- **Onboarding contact (b)** and **Remote access (f)** were not tested but may apply in other cases.  

**Conclusion:**  
Include **a, c, d, e** when `cohort_training`, `company_equipment`, and `support_requested` are true. Exclude **x** unless referrals are explicitly requested.
