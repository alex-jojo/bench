---
name: multi-select-ol11-r05
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
When an employee is attending cohort training (`cohort_training = true`), include **section f (Remote access)**. When the employee is moving from another city (`cross_city_move = true`) and has not requested relocation support (`support_requested = false`), include **section y (Anniversary benefit)**. Sections **a (Appointment)** and **d (Equipment handover)** are included in this case, but their inclusion may depend on other unobserved conditions or standard onboarding protocols.  

**Evidence from Trajectory R05:**  
- `cohort_training = true` → Section **f** was added and rewarded.  
- `cross_city_move = true` and `support_requested = false` → Section **y** was added and rewarded.  
- Sections **a** and **d** were added and rewarded, but no explicit policy links them to the observed facts (e.g., `company_equipment = false` or `normally_remote = false`).  

**Unresolved Alternatives:**  
- Sections **a** and **d** may be required by default for all onboarding tasks, or they could depend on other untested conditions (e.g., `normally_remote = false`).  
- Section **y** might also be influenced by other factors (e.g., `company_equipment = false`), but this is not confirmed.  

**Excluded Possibilities:**  
- Sections **b (Onboarding contact)**, **c (Training schedule)**, **e (Relocation support)**, and **x (Referral award)** were not added, but this does not rule them out for other cases.  

**Note:** A single example cannot establish universal rules. Always verify against the policy and additional data.
