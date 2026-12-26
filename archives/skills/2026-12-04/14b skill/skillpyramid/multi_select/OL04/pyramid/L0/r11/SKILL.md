---
name: multi-select-ol04-r11
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Observed Rules (Established by R11):**  
- **Section a (Position/Start Date)** is required when `normally_remote` is **true** (employee usually works remotely).  
- **Section b (Contact Info)** is always required.  
- **Section c (Training Details)** is required when `cohort_training` is **true**.  
- **Section d (Handover Method/Date)** is always required.  
- **Section f (Access Slot)** is required when `normally_remote` is **true**.  

**Excluded Possibility:**  
- **Section e (Relocation Support)** is **not** required when `support_requested` is **false**, even if `cross_city_move` is **true** (as in R11).  

**Unresolved Alternatives:**  
- The inclusion of **Section g (Equipment)** (if it exists in the catalog) is **untested** in this episode. While `company_equipment` is **true** in R11, the draft did not include it, leading to task failure. This suggests it may be required, but the evidence is inconclusive without explicit policy rules.  

**Key Constraints:**  
- Duplicate sections (e.g., Section a added twice in R11) **invalidate** the letter, even if all fields are correct.  
- Missing required sections (e.g., Section g if it exists) **prevents success**, regardless of other correct inclusions.  

**Cited Evidence:**  
- R11’s final draft included Sections a, b, c, d, f but failed due to missing required sections (likely Section g) and a duplicate Section a.  
- Task success depends on **all required sections** being present **once** with **correct fields**.  

**Actionable Insight:**  
Always verify the catalog’s full list of sections and their dependency rules. For this instance, ensure `company_equipment` being **true** triggers inclusion of the equipment section (if applicable) and avoid duplicates.
