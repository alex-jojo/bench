---
name: multi-select-ol08-r07
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
- **Relocation support (e)** is included if `support_requested` is true.  
- **Equipment handover (d)** is excluded if `company_equipment` is false.  
- **Training schedule (c)** is excluded if `cohort_training` is false.  
- **Referral award (x)** and **Anniversary benefit (y)** are unrelated to the provided facts and should not be added.  

**Observations:**  
- The trajectory added `e` (rewarded) because `support_requested` is true.  
- `d` was added (rewarded) despite `company_equipment` being false, which contradicts the policy. This may indicate an error in the tool's logic.  
- `c` was added (unrewarded), but `cohort_training` is false, so it should be excluded.  
- `x` and `y` were added (rewarded for `x`) but are unrelated to the facts.  

**Unresolved Alternatives:**  
- **Remote access (f)** was not tested but might be relevant due to `normally_remote` being true.  
- **Appointment (a)** and **Onboarding contact (b)** were added without explicit fact dependencies, suggesting they are always required.  

**Evidence Rules Out:**  
- `c`, `d`, `x`, and `y` are not valid in this case based on the facts.  

**Cited Trajectory IDs:**  
- `d` added despite `company_equipment: false` (rewarded, but likely incorrect).  
- `x` added without fact basis (rewarded, but likely incorrect).  

This skill emphasizes fact-based inclusion/exclusion of sections and highlights unresolved dependencies (e.g., `f`).
