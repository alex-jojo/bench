---
name: multi-select-ol05-r12
description: |
  Provisional Skill: Section Inclusion and Field Accuracy Based on Attributes
---

### Provisional Skill: Section Inclusion and Field Accuracy Based on Attributes  

**Supported Rules:**  
1. **Section Inclusion:** Sections are required if they align with at least one of the five attributes (`cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, `normally_remote`). For example:  
   - Section "a" (Position/Start Date) is always required (no attribute dependency).  
   - Section "b" (Contact Info) is always required.  
   - Section "d" (Handover Details) is required **only if** `cross_city_move` is true (which it is here).  

2. **Field Accuracy:** Fields in a section must exactly match the reference data. For instance:  
   - Section "d"’s `handover_method` must be "courier delivery" (from reference), not "Unassigned" (as written in the failed attempt).  

**Evidence from Trajectory R12:**  
- **Inclusion:** Section "d" was included because `cross_city_move` is true. However, its `handover_method` field was incorrectly set to "Unassigned" instead of the reference value "courier delivery," leading to a reward of 0.  
- **Exclusion:** No evidence rules out the possibility that other sections (e.g., "c" or "e") might depend on untested attributes (e.g., `support_requested` or `normally_remote`).  

**Unresolved Alternatives:**  
- The failure could stem from a misalignment between attribute logic and section inclusion (e.g., section "d" might depend on `support_requested` instead of `cross_city_move`).  
- The incorrect field value in section "d" might reflect a general oversight in copying reference data, not a specific attribute rule.  

**Citation:** Trajectory R12 (steps 3 and 4), where section "d"’s `handover_method` was incorrectly populated.
