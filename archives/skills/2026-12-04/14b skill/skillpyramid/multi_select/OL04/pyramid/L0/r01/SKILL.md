---
name: multi-select-ol04-r01
description: |
  Provisional Skill: Onboarding Section Inclusion Based on Work Order Flags
---

### Provisional Skill: Onboarding Section Inclusion Based on Work Order Flags

**Observed Inclusion Rules (Confirmed by Evidence):**  
- **Section `e` (Relocation Support)** is included when `support_requested` is **true** (as in this case, with `relocation_contact` and `relocation_deadline` fields populated).  
- **Sections `a` and `b`** (Position/Start Date and Contact Info) are always required, as they were included in this attempt and no rejection occurred.  

**Excluded Possibilities (Evidence Rules Out):**  
- Sections dependent on `cross_city_move` (e.g., relocation logistics) are **not required** here, as `cross_city_move` is **false** and no such section was needed.  
- Sections tied to `company_equipment` or `cohort_training` (both **false**) were not included, consistent with their absence in the draft.  

**Unresolved Alternatives (Need Further Testing):**  
- **Section `d` (Training Details)** might be required if `training_session` and `training_date` are present in the reference, but this case did not include it. The task failure suggests missing sections, but it is unclear whether `d` or other sections (e.g., benefits/referral) were omitted.  
- **Section `f` (Benefits/Referral)** might be conditionally required if `normally_remote` is **true**, but this was not tested here.  

**Caveats:**  
- This instance’s failure may stem from missing required sections (e.g., `d` or `f`) or incorrect field values. The evidence does not confirm whether `normally_remote` or `referral_code` trigger additional sections.  
- A single episode cannot establish "always" or "never" rules. For example, `support_requested` being **true** might require more than just section `e`.  

**Trajectory ID:** R01  
**Key Observations:**  
- Sections `a`, `b`, and `e` were appended with correct fields but did not result in success, suggesting other sections were missing.  
- `submit()` was called but earned 0 reward, indicating incomplete or incorrect draft content.  

**Actionable Insight:**  
When `support_requested` is **true**, include section `e` with `relocation_contact` and `relocation_deadline`. Always include `a` and `b`. Test whether `d` (training) or `f` (benefits/referral) are required based on `training_session` or `normally_remote`.
