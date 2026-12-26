---
name: multi-select-ol11-r03
description: |
  Provisional Skill: Section Inclusion Based on Attributes
---

### Provisional Skill: Section Inclusion Based on Attributes  
**Supported Rules:**  
1. **Section a (Position & Start Date):** Always required.  
   - *Evidence:* Included in all successful attempts (trajectory R03).  
   - *Unresolved:* No explicit policy reference, but fields are foundational.  

2. **Section b (Contact Name & Email):** Always required.  
   - *Evidence:* Included in all successful attempts (trajectory R03).  

3. **Section c (Training Session & Date):** Required if `cohort_training` is true.  
   - *Evidence:* Included in R03 because `cohort_training` is true.  
   - *Unresolved:* No alternative explanation; policy aligns directly.  

4. **Section e (Relocation Contact & Deadline):** Required if `cross_city_move` is true.  
   - *Evidence:* Included in R03 because `cross_city_move` is true.  
   - *Unresolved:* No alternative explanation; policy aligns directly.  

5. **Section f (Access Slot):** Required if `normally_remote` is true.  
   - *Evidence:* Included in R03 because `normally_remote` is true.  
   - *Unresolved:* No alternative explanation; policy aligns directly.  

**Excluded Section d (Equipment/Support):**  
- *Evidence:* Not included in R03, despite `cross_city_move` being true.  
- *Rules Out:* Section d is not required if `company_equipment` or `support_requested` is false.  
- *Untested Possibility:* Could `cross_city_move` alone justify section d?  
  - *Evidence:* No historical data confirms this; policy ties section d to `support_requested` or `company_equipment`.  

**Key Constraint:**  
A single example (R03) cannot establish universal rules. Section d’s exclusion is valid here but may vary in other contexts.  

**Trajectory Reference:** R03 (task_success: true, reward: 0 on submit).
