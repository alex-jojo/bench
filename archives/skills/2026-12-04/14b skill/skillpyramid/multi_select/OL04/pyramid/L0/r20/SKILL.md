---
name: multi-select-ol04-r20
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Observed Inclusions (Confirmed by Task Success):**  
- **Sections `a` and `b` are always required.**  
  - Section `a` (position, start date) and `b` (contact info) were included regardless of flags.  
  - *Evidence:* These sections were written in all steps of the successful episode (ID: R20).  

- **Section `e` (relocation contact/deadline) is required when `cross_city_move` and `support_requested` are both true.**  
  - In this case, `cross_city_move: true` and `support_requested: true` → Section `e` was included.  
  - *Evidence:* Section `e` was written and rewarded in the trajectory.  

- **Section `f` (access slot) is required when `normally_remote` is true.**  
  - Here, `normally_remote: true` → Section `f` was included.  
  - *Evidence:* Section `f` was written and rewarded in the trajectory.  

**Untested Possibilities (Not Ruled Out):**  
- **Sections not included here (e.g., training, equipment, handover) may be required under other flag combinations.**  
  - *Example:* If `cohort_training` were true, a training section might be needed.  
  - *Evidence:* No data on these sections in this episode, so their inclusion depends on untested conditions.  

**Excluded Cases (Ruled Out by Evidence):**  
- **Sections related to `company_equipment` or `cohort_training` are not required when those flags are false.**  
  - In this case, `company_equipment: false` and `cohort_training: false` → No equipment/training sections were included.  
  - *Evidence:* Task success with no such sections in the draft.  

**Alternative Explanations Reserved:**  
- The policy allows up to two attributes to determine section inclusion. For example, `section f` might depend on both `normally_remote` and `access_slot` existence, but this is unresolved.  

**Summary:**  
Use sections `a` and `b` always. Include `e` if `cross_city_move` and `support_requested` are true. Include `f` if `normally_remote` is true. Avoid sections tied to false flags (`company_equipment`, `cohort_training`).
