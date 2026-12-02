---
name: multi-select-ol11-r06
description: |
  Provisional Skill: Section Inclusion Rules Based on Flags
---

### Provisional Skill: Section Inclusion Rules Based on Flags

**Supported Rules:**
1. **Section 'a' (Position & Start Date):** Always required.  
   - *Evidence:* Included in all successful attempts (trajectory R06).  
   - *Unresolved:* No explicit flag dependency, but consistently included.

2. **Section 'b' (Contact Info):** Always required.  
   - *Evidence:* Included in all successful attempts (trajectory R06).  
   - *Unresolved:* No flag dependency, but consistently included.

3. **Section 'c' (Training Details):** Required if `cohort_training` is **true**.  
   - *Evidence:* Included in R06 (cohort_training: true).  
   - *Excluded:* Not included when `cohort_training` is false (untested).

4. **Section 'd' (Handover Details):** Required if `cross_city_move` is **false**.  
   - *Evidence:* Included in R06 (cross_city_move: false).  
   - *Excluded:* Not included when `cross_city_move` is true (untested).

5. **Section 'f' (Access Slot):** Required if `normally_remote` is **true**.  
   - *Evidence:* Included in R06 (normally_remote: true).  
   - *Excluded:* Not included when `normally_remote` is false (untested).

**Unresolved Alternatives:**
- **Section 'e' (Relocation Support):** May depend on `support_requested` (true/false).  
  - *Evidence:* Not included in R06 (support_requested: false).  
  - *Untested:* Could be required if `support_requested` is true.  
- **Section 'g' (Company Equipment):** May depend on `company_equipment` (true/false).  
  - *Evidence:* Not included in R06 (company_equipment: true).  
  - *Untested:* Could be required if `company_equipment` is true.  

**Key Constraints:**  
- A single example cannot establish "always/never" rules.  
- Evidence rules out inclusion for sections 'c', 'd', 'f' when their respective flags are false.  
- Untested possibilities (e.g., sections 'e'/'g') require further validation.  

**Trajectory Reference:** R06 (successful task_success with sections a, b, c, d, f).
