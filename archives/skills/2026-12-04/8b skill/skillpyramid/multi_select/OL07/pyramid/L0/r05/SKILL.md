---
name: multi-select-ol07-r05
description: |
  Provisional Skill: Section Inclusion Based on Attribute Combinations
---

### Provisional Skill: Section Inclusion Based on Attribute Combinations

**Supported Rules:**  
1. **Relocation Sections (e):** Required when `cross_city_move` is true (confirmed by inclusion in the draft).  
2. **Training Sections (c):** Required when `cohort_training` is true (confirmed by inclusion).  
3. **Contact Sections (b):** Always required (confirmed by inclusion).  
4. **Remote Work Sections (e.g., access_slot):** Possibly required when `normally_remote` is true, but not explicitly included here.  

**Applicability:**  
- Sections are included based on **single attributes** (e.g., `cross_city_move` → section e, `cohort_training` → section c) or **combinations of up to two attributes** (e.g., `normally_remote` + `support_requested` → hypothetical section).  
- The policy allows **always required**, **never required**, or **conditional** (based on 1–2 attributes) rules.  

**Unresolved Alternatives:**  
- **Section d (company_equipment):** Not included despite `company_equipment` being false. Could be **never required** or **conditionally excluded** (e.g., if false).  
- **Section f (benefit_name):** Present in reference data but not written. May depend on `normally_remote` (true) or other untested rules.  

**Evidence:**  
- Trajectory R05 includes sections tied to `cross_city_move` (e) and `cohort_training` (c).  
- Submission failed due to missing sections (e.g., access_slot), suggesting **untested rules** for `normally_remote` or other attributes.  
- No evidence rules out **always required** sections (e.g., contact info), but missing sections indicate **conditional dependencies** not fully mapped.  

**Caveat:** A single episode cannot confirm "always" or "never" rules. Further testing is needed for combinations like `normally_remote` + `support_requested`.
