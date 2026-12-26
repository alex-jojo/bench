---
name: multi-select-ol04-r06
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
When `cross_city_move` is **true**, include **e (Relocation support)** regardless of `support_requested`.  
- **Evidence:** Trajectory `R06` included `e` despite `support_requested` being false.  
- **Unresolved:** Whether `d (Equipment handover)` is required when `company_equipment` is false (trajectory included `d` here, but policy may not explicitly link it to `cross_city_move`).  

**Always Required:**  
- **a (Appointment)** was added first and rewarded, suggesting it is mandatory for all onboarding tasks.  

**Unresolved Alternatives:**  
- `x (Referral award)` and `y (Anniversary benefit)` were included but lack direct ties to the provided facts. Their inclusion may depend on unstated conditions or be part of a broader policy not reflected in the current facts.  

**Excluded Possibilities:**  
- `b (Onboarding contact)` and `c (Training schedule)` were not added. Since `cohort_training` is false, `c` may be excluded. `b` may not apply if no contact details are requested.  

**Note:** A single example (trajectory `R06`) does not confirm universal rules. Alternative explanations for `d`, `x`, and `y` remain possible.
