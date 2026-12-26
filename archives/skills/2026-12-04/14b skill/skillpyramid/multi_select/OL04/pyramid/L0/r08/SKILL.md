---
name: multi-select-ol04-r08
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Supported Rules (Established by Observations):**  
- **Section `a` (Position & Start Date):** Always required. Observed in all successful episodes (e.g., `T18` includes it).  
- **Section `b` (Contact Info):** Always required. Observed in `T18` and implied by policy consistency.  
- **Section `c` (Training Details):** Required if `cohort_training` is true (as in `T18`, where `cohort_training: true`).  
- **Section `e` (Relocation Info):** Required if `support_requested` is true (as in `T18`, where `support_requested: true`).  

**Unresolved Alternatives:**  
- **Section `d` (Equipment Details):** Not included in `T18` (since `company_equipment: false`). Unclear if it is excluded by `company_equipment: false` or if other attributes (e.g., `normally_remote`) might also affect it.  
- **Section `f` (Benefits):** Not tested in `T18` (benefit data exists in reference but no section `f` was written). Evidence does not rule out conditional inclusion (e.g., based on `normally_remote` or `referral_code`).  

**Excluded Possibilities:**  
- **Section `g` (Remote Work Setup):** Not applicable here (employee is not `normally_remote`). No evidence suggests it would be required under other conditions.  

**Caveats:**  
- A single example cannot confirm always/never rules. For instance, `section e` might also depend on `cross_city_move` (which was false in `T18`), but this case does not test that combination.  
- Alternative explanations (e.g., `section e` triggered by `support_requested` alone) are plausible but unverified by other data.  

**Trajectory Reference:**  
- Episode `T18` (task_success: true) confirms inclusion of sections `a`, `b`, `c`, and `e` under the observed flag values.
