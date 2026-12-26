---
name: multi-select-ol05-r10
description: |
  Provisional Skill: Section Inclusion Based on Attributes
---

### Provisional Skill: Section Inclusion Based on Attributes

**Supported Rule:**  
Section `x` (referral_code) is **not required** when `normally_remote` is **true**. This is evidenced by the trajectory where including section `x` resulted in a reward of `0` (step 6), indicating it was an unneeded section. The employee's `normally_remote` flag was `true`, aligning with the exclusion of section `x`.

**Applicability:**  
- **Section `x`** is excluded when `normally_remote` is `true`.  
- **Other sections** (a, b, c, e, f) were correctly included based on attributes:  
  - `a` (position/start_date): Always required.  
  - `b` (contact details): Always required.  
  - `c` (training): Required if `cohort_training` is `true`.  
  - `e` (relocation): Required if `cross_city_move` and `support_requested` are both `true`.  
  - `f` (access slot): Required if `normally_remote` is `true`.  

**Unresolved Alternative:**  
Section `x` might be required under other conditions (e.g., `company_equipment` or `support_requested`), but the evidence here does not confirm this. The current trajectory only rules out its inclusion when `normally_remote` is `true`.  

**Evidence Cited:**  
- Trajectory `R10`: Section `x` was written with a reward of `0`, indicating it was unneeded.  
- `normally_remote` flag was `true` in the work order.  
- Task success was `false` due to incorrect inclusion of section `x`.  

**Conclusion:**  
The skill identifies that section `x` is conditionally excluded when `normally_remote` is `true`, while other sections follow explicit attribute-based rules. Unresolved cases involve potential dependencies on other attributes for section `x`.
