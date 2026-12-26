---
name: multi-select-ol11-r05
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Observed Inclusion Rules (from R05):**  
- **Sections a and b** are always included (position/start_date, contact details).  
- **Section e** (relocation info) is included when `cross_city_move` is **true**.  
- **Section f** (access slot) is included when `normally_remote` is **false**.  

**Evidence:**  
- In R05, `cross_city_move: true` triggered section e (relocation contact/deadline).  
- `normally_remote: false` triggered section f (access slot).  
- Sections a and b were included regardless of attributes.  

**Unresolved Alternatives:**  
- **Section e** might also depend on `support_requested` (though it was `false` here, and e was still included).  
- **Section f** could be tied to `company_equipment` (which was `false` here, but f was included).  

**Excluded Possibilities:**  
- No evidence suggests `company_equipment` or `cohort_training` affect section inclusion in this case.  

**Note:** A single episode cannot confirm universal rules. Further data is needed to validate these patterns.
