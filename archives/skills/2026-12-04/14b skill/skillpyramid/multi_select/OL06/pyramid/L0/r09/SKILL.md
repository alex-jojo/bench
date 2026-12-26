---
name: multi-select-ol06-r09
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Inclusions (Evidence):**  
- **Section `c` (Training Details)** is included when `cohort_training` is **true**.  
  *(Trajectory R09: `cohort_training` = true → section `c` written.)*  
- **Section `e` (Relocation Support)** is included when `cross_city_move` is **true**.  
  *(Trajectory R09: `cross_city_move` = true → section `e` written.)*  
- **Section `f` (Access Slot)** is included when `normally_remote` is **true**.  
  *(Trajectory R09: `normally_remote` = true → section `f` written.)*  

**Unresolved Alternatives:**  
- **Section `d` (Equipment Issuance)** is not included in this case, but `company_equipment` is **false**. This aligns with the hypothesis that `company_equipment` = **false** → exclude section `d`. However, this remains untested (no evidence from this trajectory).  
- **Section `g` (Relocation Support Request)** is not included, though `support_requested` is **true**. This suggests `support_requested` may not directly trigger a section, but this is unconfirmed (no evidence rules it out).  

**Excluded Possibilities:**  
- **Section `a` (Position/Start Date)** and **`b` (Contact Info)** are always required, as they were included regardless of flags.  
- **Section `h` (Referral Code/Benefit)** is not included in this case, but the reference data contains these fields. This may indicate they are conditionally required (e.g., only if `referral_code` exists), but no flags directly tie to this.  

**Applicability:**  
This skill applies to cases where `cohort_training`, `cross_city_move`, or `normally_remote` are **true**. Other flags (e.g., `support_requested`, `company_equipment`) require further testing to confirm their linkage to sections.  

**Caveat:**  
A single example cannot establish universal rules. For instance, `support_requested` = **true** in this case did not trigger a section, but this may vary in other scenarios. Always verify with additional data.
