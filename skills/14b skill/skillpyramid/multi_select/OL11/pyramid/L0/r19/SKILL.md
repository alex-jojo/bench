---
name: multi-select-ol11-r19
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Inclusions (Established by R19):**  
- **Sections a, b, c, d, e, f** were included when:  
  - `cohort_training` = true (section c: training details)  
  - `company_equipment` = true (implied via handover method in section d)  
  - `cross_city_move` = true (section e: relocation contact/deadline)  
  - `normally_remote` = true (possibly influencing section f: access slot)  

**Untested Possibilities:**  
- Whether `support_requested` = false excludes sections related to relocation support (not observed here).  
- Whether `normally_remote` = true affects inclusion of remote-work-specific sections (no conflicting evidence).  

**Excluded Alternatives (Ruled Out by R19):**  
- No evidence that `company_equipment` = false would exclude section d (handover method).  
- No evidence that `cross_city_move` = false would exclude section e (relocation details).  

**Unresolved Cases:**  
- Whether sections depend on combinations of attributes (e.g., `cross_city_move` + `support_requested`).  
- Whether `normally_remote` = false would omit section f (access slot).  

**Applicability:**  
Use the observed sections for the given flag combination. Reserve judgment on untested attribute interactions.  

**Citations:**  
- Trajectory R19: All sections a–f were appended with correct fields, task_success = true.  
- No conflicting historical records provided.
