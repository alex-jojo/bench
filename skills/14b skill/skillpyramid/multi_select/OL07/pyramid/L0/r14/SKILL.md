---
name: multi-select-ol07-r14
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Supported Rules:**  
- **Sections `a` (Position/Start Date) and `b` (Contact Info)** are **always required** regardless of attributes.  
- **Section `c` (Training Details)** is required when `cohort_training` is **true**.  
- **Section `e` (Relocation Info)** is required when `cross_city_move` is **true** (regardless of `support_requested` status).  

**Applicability:**  
In this case, `cohort_training: true` and `cross_city_move: true` triggered sections `c` and `e`, respectively. Sections `a` and `b` were included as mandatory. The absence of `company_equipment: true` or `normally_remote: true` suggests sections related to equipment or remote work (e.g., `d`, `f`) were excluded, but this remains untested.  

**Unresolved Alternatives:**  
- **Untested:** Does `support_requested: true` require additional sections (e.g., `g` for relocation support)?  
- **Untested:** Are sections like `h` (benefits) required when `benefit_name` is provided in the reference?  
- **Ruled Out:** Sections unrelated to training, relocation, or basic contact/position data (e.g., `i`, `j`) were not included, but this lacks confirmation from other episodes.  

**Evidence Cited:**  
- Trajectory **R14** (task_success: true) included sections `a`, `b`, `c`, and `e` under conditions:  
  - `cohort_training: true` → section `c` used.  
  - `cross_city_move: true` → section `e` used.  
  - No evidence of `company_equipment` or `normally_remote` triggering sections.  

**Note:** A single episode cannot confirm universal rules. Further testing is needed to validate exclusions or attribute combinations (e.g., `cross_city_move: true` + `support_requested: true`).
