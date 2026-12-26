---
name: multi-select-ol11-r15
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
- **Include section `e` (Relocation support)** when `support_requested` is true.  
- **Include section `c` (Training schedule)** when `cohort_training` is true.  
- **Exclude sections `x` (Referral award) and `y` (Anniversary benefit)** unless explicitly tied to facts not present here (e.g., referrals or anniversaries).  

**Observations from Trajectory R15:**  
- `support_requested` = true → Section `e` was correctly added (rewarded).  
- `cohort_training` = true → Section `c` was **not** added (task failed; likely a missing required section).  
- `company_equipment` = false → Section `d` (Equipment handover) was added but **not excluded** (rewarded, suggesting it may be required regardless of equipment issuance).  
- Sections `x` and `y` were added but **not rewarded**, indicating they are unrelated to the facts.  

**Unresolved Alternatives:**  
- Whether `d` (Equipment handover) is required when `company_equipment` is false remains untested (evidence does not rule it out).  
- Whether `a` (Appointment) and `b` (Onboarding contact) are always required is unclear (they were added but only `a` was rewarded).  

**Conclusion:**  
The task failed due to missing `c` (Training schedule) and including irrelevant sections (`x`, `y`). Future tasks should prioritize fact-driven inclusions (e.g., `e`, `c`) and avoid sections unrelated to the five defined facts.
