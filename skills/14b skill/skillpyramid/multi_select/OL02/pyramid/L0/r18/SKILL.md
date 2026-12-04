---
name: multi-select-ol02-r18
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Supported Inclusion Rules (Evidence from R18):**
- **Section 'e' (Relocation Support)** is included when `cross_city_move` is **true** and `support_requested` is **true**.  
  *(Observed in R18: Both flags were true, and section 'e' was written.)*

- **Section 'c' (Training Details)** is included when `cohort_training` is **true**.  
  *(Observed in R18: `cohort_training` was true, and section 'c' was written.)*

- **Section 'f' (Access Slot)** is included when `normally_remote` is **true**.  
  *(Observed in R18: `normally_remote` was true, and section 'f' was written.)*

**Excluded Cases (Evidence from R18):**
- **Section 'd' (Company Equipment)** is **not** included when `company_equipment` is **false**.  
  *(Observed in R18: `company_equipment` was false, and no section 'd' was written.)*

**Unresolved Alternatives:**
- The policy allows sections to depend on **at most two attributes**. No evidence here confirms whether combinations like `cross_city_move` + `normally_remote` (both true in R18) are necessary for section 'e' or if other attributes (e.g., `support_requested`) are sufficient alone.  
- No evidence rules out sections like 'g' (Benefits) or 'h' (Referral Code) from being required under other attribute combinations.  

**Caveat:**  
A single successful episode cannot establish universal rules. For example, section 'e' might also be required if `cross_city_move` is true **without** `support_requested`, but this case is untested. Similarly, sections not written here (e.g., 'd') might be required under different attribute configurations.  

**Trajectory Evidence:**  
- R18: `task_success` = true, sections [a, b, c, e, f] included.  
- Flags: `cohort_training`=true, `cross_city_move`=true, `support_requested`=true, `normally_remote`=true.
