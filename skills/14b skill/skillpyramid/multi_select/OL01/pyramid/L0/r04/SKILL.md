---
name: multi-select-ol01-r04
description: |
  Provisional Skill
---

### Provisional Skill

**Rule 1: Training Schedule (c) is required if cohort_training is true.**  
- Observed in this case: `cohort_training = true` → section `c` was added.  
- Evidence confirms this dependency.

**Rule 2: Equipment Handover (d) is required regardless of company_equipment.**  
- Observed: `company_equipment = false` but section `d` was added.  
- This suggests `d` is always required, independent of equipment issuance.

**Rule 3: Relocation Support (e) is not required if cross_city_move is false, even if support_requested is true.**  
- Observed: `cross_city_move = false` and `support_requested = true` → section `e` was not added.  
- Evidence rules out `e` in this scenario.

**Rule 4: Appointment (a), Onboarding Contact (b), Referral Award (x), and Anniversary Benefit (y) are standard sections for onboarding.**  
- These were added without explicit fact dependencies, but their inclusion was rewarded.  
- Policy may require these sections unconditionally for all onboarding tasks.

**Untested Possibilities:**  
- Whether Remote Access (f) is required when `normally_remote = true`.  
- Whether Referral Award (x) and Anniversary Benefit (y) depend on other hidden conditions (e.g., tenure, referrals).  

**Unresolved Cases:**  
- The policy does not clarify if `x` and `y` are always required or conditional.  
- The inclusion of `d` when `company_equipment = false` may not generalize to all cases.  

**Trajectory IDs Cited:**  
- `R04` (initial request and steps).  
- Observations: `cohort_training = true`, `cross_city_move = false`, `support_requested = true`, `company_equipment = false`, `normally_remote = true`.
