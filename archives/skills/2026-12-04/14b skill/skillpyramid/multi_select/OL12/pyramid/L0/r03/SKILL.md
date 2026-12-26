---
name: multi-select-ol12-r03
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
Include the following sections based on the work order flags:  
- **Sections a and b** are always required (position/start_date, contact info).  
- **Section c** is required if `cohort_training` is true (training details).  
- **Section d** is required if `company_equipment` is true (handover method/date).  
- **Section e** is required if `support_requested` is true (relocation contact/deadline).  
- **Section f** is required if `normally_remote` is true (access slot).  

**Observations:**  
- In this case, all flags except `cross_city_move` were true (`support_requested`, `cohort_training`, `company_equipment`, `normally_remote`). The successful draft included sections a–f, confirming the rules above.  
- **Section e** was included despite `cross_city_move` being false, supporting the rule that `support_requested` alone triggers it.  

**Unresolved Alternatives:**  
- The policy allows up to two attributes per section. While `support_requested` alone explains section e's inclusion here, it is **untested** whether `cross_city_move` (false in this case) might also influence it.  
- No evidence rules out combinations like `company_equipment` + `normally_remote` affecting section d or f.  

**Caveat:**  
A single example cannot confirm "always" or "never" rules. For instance, section e might also depend on `cross_city_move`, but this case does not test that. Alternative explanations (e.g., `support_requested` + `cross_city_move`) remain plausible.  

**Trajectory ID:** R03  
**Evidence:** Task success with all sections included per the above rules.
