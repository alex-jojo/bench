---
name: multi-select-ol10-r13
description: |
  Provisional Skill: Section Inclusion Based on Cross-City Move and Relocation Support
---

### Provisional Skill: Section Inclusion Based on Cross-City Move and Relocation Support  

**Supported Rules:**  
1. **Section "a" (Position & Start Date):** Always required.  
   - *Evidence:* Included in all successful drafts (e.g., trajectory R13).  
   - *Unresolved:* No explicit attribute dependency noted, but field values are universally required.  

2. **Section "b" (Contact Info):** Required if `cross_city_move` is true.  
   - *Evidence:* Included in R13 (cross_city_move: true).  
   - *Untested:* Could also depend on `support_requested` or `normally_remote`.  

3. **Section "d" (Handover Details):** Required if `cross_city_move` is true.  
   - *Evidence:* Included in R13 (cross_city_move: true).  
   - *Untested:* Might also depend on `company_equipment` or `relocation_deadline`.  

4. **Section "e" (Relocation Support):** Required if `support_requested` is true.  
   - *Evidence:* Included in R13 (support_requested: true).  
   - *Untested:* Could also depend on `cross_city_move` or `relocation_deadline`.  

**Excluded Possibilities:**  
- **Section "c" (Training):** Not included because `cohort_training` is false.  
  - *Evidence:* R13 omitted this section despite `training_session` and `training_date` in the reference.  
  - *Ruled Out:* Training-related sections are excluded when `cohort_training` is false.  

**Unresolved Alternatives:**  
- **Section "f" (Benefit/Voucher):** Not included, but `benefit_name` is present in the reference.  
  - *Possibility:* May depend on `normally_remote` (false here) or other untested attributes.  
  - *Evidence Rules Out:* No explicit dependency in R13.  

**Applicability Constraints:**  
- Rules apply to at most two attributes (e.g., `cross_city_move` and `support_requested`).  
- Single examples (e.g., R13) cannot establish universal rules (e.g., "always include section e").  

**Citations:**  
- Trajectory R13: `cross_city_move` and `support_requested` are true, leading to inclusion of sections b, d, e, and a.  
- Trajectory R13: `cohort_training` is false, ruling out section c.
