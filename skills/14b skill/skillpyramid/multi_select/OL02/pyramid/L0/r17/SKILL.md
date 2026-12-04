---
name: multi-select-ol02-r17
description: |
  Provisional Skill: Section Inclusion Rules
---

### Provisional Skill: Section Inclusion Rules

**Established Inclusions (Evidence):**  
- **Section e (Relocation Details):** Required when `cross_city_move` and `support_requested` are both **true** (observed in trajectory R17).  
- **Section d (Handover Method):** Required when `company_equipment` is **true** (observed in trajectory R17).  
- **Sections a (Position/Start Date), b (Contact Info):** Always included, regardless of flags (observed in trajectory R17).  
- **Section f (Access Slot):** Included when `training_date` is present in the reference data (observed in trajectory R17).  

**Excluded Possibilities (Evidence Rules Out):**  
- No evidence supports that `normally_remote` alone or in combination with other flags affects section inclusion.  
- No evidence confirms that `cohort_training` (false in R17) influences any section.  

**Unresolved Alternatives (Untested):**  
- Whether `training_session` (e.g., "TR-8031") alone or with `training_date` triggers section f.  
- Whether other combinations of flags (e.g., `normally_remote` + `company_equipment`) might influence sections not observed here.  
- Whether sections like c or g (not used in R17) are conditionally required under different flag states.  

**Notes:**  
This skill is provisional. A single example cannot confirm universal rules. For instance, section e might also appear in cases where `support_requested` is false but `cross_city_move` is true, or vice versa. Further testing is needed to validate these inferences.  

**Cited Trajectory:** R17 (task_success: true).
