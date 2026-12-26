---
name: multi-select-ol07-r16
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
- **Equipment handover (d)** is required when `company_equipment` is true.  
- **Training schedule (c)** is required when `cohort_training` is true.  
- **Appointment (a)** and **Onboarding contact (b)** are always required for new hires.  
- **Relocation support (e)** is excluded when `support_requested` is false, even if `cross_city_move` is true.  
- **Remote access (f)** and **Referral award (x)** are unresolved; their inclusion depends on unstated policies.  

**Evidence:**  
- `company_equipment = true` → Section `d` added (rewarded).  
- `cohort_training = true` → Section `c` was missing (task failure).  
- `support_requested = false` → Section `e` excluded.  
- `normally_remote = false` → Section `f` may be irrelevant.  
- Section `x` (Referral award) was added but not justified by the facts.  

**Unresolved Alternatives:**  
- Whether `f` (Remote access) is required when `normally_remote = false` is untested.  
- Whether `x` (Referral award) is ever required for onboarding is untested.  

**Trajectory IDs:**  
- Step 3: `d` added (rewarded).  
- Step 5: `x` added (unjustified).  
- Outcome: Task failed due to missing `c` (Training schedule).  

**Conclusion:**  
Always include `a`, `b`, `c`, and `d` for this case. Exclude `e`. Avoid `x` and `f` unless additional policies apply.
