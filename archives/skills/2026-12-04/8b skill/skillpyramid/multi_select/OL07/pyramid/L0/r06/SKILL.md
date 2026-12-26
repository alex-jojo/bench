---
name: multi-select-ol07-r06
description: |
  **Skill: Onboarding Letter Section Inclusion Rules**
---

**Skill: Onboarding Letter Section Inclusion Rules**  
**Supported Rules:**  
1. **Section A (Position & Start Date):** Always required.  
   - *Evidence:* Included in all successful attempts (trajectory R06).  
   - *Unresolved:* No alternative explanations; this section is universally mandated.  

2. **Section B (Contact Details):** Required if the employee is normally remote (`normally_remote: true`).  
   - *Evidence:* Included in R06 (employee is normally remote).  
   - *Unresolved:* Could also depend on other attributes (e.g., cross-city moves), but current data only confirms `normally_remote` as a trigger.  

3. **Section E (Relocation Details):** Required if `cross_city_move: true` **and** `support_requested: true`.  
   - *Evidence:* Included in R06 (both flags are true).  
   - *Untested Possibility:* Might also apply if `company_equipment: true` or `cohort_training: true`, but no historical data confirms this.  

4. **Section F (Access Slot):** Required if `normally_remote: true`.  
   - *Evidence:* Included in R06 (employee is normally remote).  
   - *Unresolved:* Could also depend on `company_equipment` or `cross_city_move`, but current data only confirms `normally_remote`.  

**Excluded Cases:**  
- **Sections C/D:** Not included in R06.  
  - *Evidence:* No attempt to write them, and the final draft did not require them.  
  - *Unresolved:* Could depend on untested attributes (e.g., `cohort_training` or `company_equipment`), but the policy limits dependencies to at most two attributes.  

**Key Constraints:**  
- A single example (R06) cannot establish "always" or "never" rules.  
- The policy prioritizes sections based on attribute combinations, not individual flags.  
- **Untested Possibility:** Section E might also depend on `company_equipment` or `cohort_training`, but this is not confirmed by the trajectory.  

**Citation:** Trajectory R06 (steps 1–4, final draft).
