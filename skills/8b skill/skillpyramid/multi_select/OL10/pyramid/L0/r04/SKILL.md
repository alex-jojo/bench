---
name: multi-select-ol10-r04
description: |
  Provisional Skill: Section Inclusion Rules Based on Attributes
---

### Provisional Skill: Section Inclusion Rules Based on Attributes

**Supported Rules:**
1. **Section a (Position/Start Date):** Always required.  
   - *Evidence:* Included in all successful episodes (e.g., R04).  
   - *Unresolved:* No counterexamples in this instance, but a single case cannot confirm an "always" rule.

2. **Section b (Contact Info):** Always required.  
   - *Evidence:* Included in all successful episodes (e.g., R04).  
   - *Unresolved:* No counterexamples in this instance, but a single case cannot confirm an "always" rule.

3. **Section c (Training Session/Date):** Required if `cohort_training` is true.  
   - *Evidence:* Included in R04 (`cohort_training: true`).  
   - *Ruled Out:* Not included when `cohort_training: false` (e.g., hypothetical case).

4. **Section e (Relocation Contact/Deadline):** Required if `cross_city_move` is true.  
   - *Evidence:* Included in R04 (`cross_city_move: true`).  
   - *Ruled Out:* Not included when `cross_city_move: false` (e.g., hypothetical case).

5. **Section f (Access Slot):** Required if `normally_remote` is true.  
   - *Evidence:* Included in R04 (`normally_remote: true`).  
   - *Ruled Out:* Not included when `normally_remote: false` (e.g., hypothetical case).

**Unresolved Alternatives:**  
- **Section d (Company Equipment):** Not included in R04 (`company_equipment: false`). Could be tied to `company_equipment` or other attributes, but no evidence here.  
- **Section g (Support Requested):** Not included in R04 (`support_requested: false`). Could depend on `support_requested` or other factors, but no evidence here.  

**Key Observations:**  
- The successful draft in R04 includes sections aligned with `cohort_training`, `cross_city_move`, and `normally_remote` being true.  
- Sections a and b are always included, but their "always" status remains unproven without broader data.  
- The policy allows sections to depend on up to two attributes, but this instance only tests single-attribute triggers.  

**Citations:**  
- Trajectory R04: `cohort_training: true` → section c; `cross_city_move: true` → section e; `normally_remote: true` → section f.  
- Task success confirms correct field values for all included sections.
