---
name: multi-select-ol06-r19
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Supported Rules (Evidence):**  
- **Section a (Position/Start Date):** Always required. Observed in all successful steps (R19 steps 1, 6).  
- **Section b (Contact Info):** Always required. Included in R19 steps 2.  
- **Section d (Handover Method/Date):** Required when `handover_method` is defined (observed in R19 step 3).  
- **Section e (Relocation Contact/Deadline):** Included when `support_requested` is true (R19 step 4), even though `cross_city_move` is false. **Untested possibility**: Whether `support_requested` alone triggers this section.  
- **Section f (Access Slot):** Required when `access_slot` is defined (R19 step 5).  

**Excluded by Evidence:**  
- **Section c (Company Equipment):** Not included in R19 despite `company_equipment` being true. Likely **never required** unless `company_equipment` is true **and** another condition (e.g., `normally_remote` false).  

**Unresolved Alternatives:**  
- **Section e:** Could be required by `support_requested` alone (as in R19) or only when `cross_city_move` is true.  
- **Section c:** May require `company_equipment` **and** `normally_remote` false (not tested here).  

**Task Failure Cause:**  
Duplicate section a (R19 step 6) and missing section c (if required by `company_equipment` true).  

**Citations:**  
- R19: `company_equipment`: true, `cross_city_move`: false, `support_requested`: true.  
- R19 steps 1–5: Correct inclusion of a, b, d, e, f. Step 6: Duplicate a (zero credit).
