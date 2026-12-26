---
name: multi-select-ol07-r06
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Supported Rules:**  
- **Section 'a' (Position & Start Date):** Always required. Observed in all successful episodes (e.g., R06).  
- **Section 'b' (Contact Info):** Always required when `contact_name` and `contact_email` are present in the work order (as in R06).  
- **Section 'e' (Relocation Details):** Required when **both** `cross_city_move` is true **and** `support_requested` is true (R06: `cross_city_move=true`, `support_requested=true`).  
- **Section 'f' (Access Slot):** Required when `normally_remote` is true (R06: `normally_remote=true`).  

**Unresolved Alternatives:**  
- **Section 'e'** might also be required if only `cross_city_move=true` (without `support_requested`). This case is untested.  
- **Section 'f'** might be excluded if `normally_remote=false`, but this scenario is not observed here.  

**Excluded Possibilities:**  
- **Section 'c' (Training Info)** and **Section 'd' (Benefit Details)** were not included in R06. Evidence does not rule out their inclusion under other conditions (e.g., if `cohort_training=true` or `benefit_name` is present).  

**Caveat:** A single episode cannot confirm "always" or "never" rules. For example, `company_equipment=false` in R06, but no section explicitly depends on this flag. Further data is needed to resolve ambiguities.  

**Trajectory Reference:** R06 (task_success=true, sections a, b, e, f included).
