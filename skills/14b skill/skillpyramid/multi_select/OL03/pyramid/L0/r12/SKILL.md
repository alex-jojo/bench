---
name: multi-select-ol03-r12
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Observed Rule:**  
When `support_requested` is **true**, include **section e** (relocation contact and deadline). When `normally_remote` is **true**, include **section f** (access slot). Sections a (position/start date) and b (contact details) are included regardless of flags in this case.

**Evidence from R12:**  
- `support_requested: true` → Section e was written with `relocation_contact` and `relocation_deadline`.  
- `normally_remote: true` → Section f was written with `access_slot`.  
- Sections a and b were included even though no flags directly reference them, suggesting they may be universally required.  

**Unresolved Alternatives:**  
- Other attributes (e.g., `cross_city_move`, `company_equipment`) may influence section inclusion in untested scenarios.  
- Sections a/b might always be required, but this case does not confirm or refute dependencies on other flags.  
- No evidence rules out `section e` being required even if `support_requested` is false.  

**Applicability:**  
This rule applies to the current instance but cannot be generalized without further data. Future tasks should test whether `support_requested` and `normally_remote` consistently dictate section e/f inclusion, and whether other flags (e.g., `cohort_training`) affect other sections.
