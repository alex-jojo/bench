---
name: multi-select-ol09-r19
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Supported Rules (Established by R19):**  
- **Section c (Training Details)** is included when `cohort_training` is **true**.  
- **Section d (Handover Details)** is included when `company_equipment` is **true**.  
- **Sections a (Position/Start Date) and b (Contact Info)** are included regardless of flags (always required).  

**Unresolved Alternatives:**  
- The relationship between `support_requested` (true) and `cross_city_move` (false) and their impact on section inclusion is **untested**. No section addressing relocation support or cross-city logistics appears in the draft, but this may depend on other conditions not observed here.  
- `normally_remote` (false) and `relocation_contact`/`deadline` fields are present in the work order but **not mapped to any section** in this case. Their inclusion rules remain unresolved.  

**Evidence:**  
- R19's successful draft includes sections a, b, c, d when `cohort_training` and `company_equipment` are true.  
- No evidence rules out the possibility that other flags (e.g., `support_requested` with `cross_city_move` true) might trigger additional sections.  

**Note:** A single example cannot confirm universal rules. Further testing is needed to validate exclusions or dependencies.
