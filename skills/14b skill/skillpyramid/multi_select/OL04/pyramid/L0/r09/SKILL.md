---
name: multi-select-ol04-r09
description: |
  Provisional Skill: Section Inclusion Based on Flags
---

### Provisional Skill: Section Inclusion Based on Flags

**Observed Inclusion Rules (from trajectory R09):**  
- **Section a** (position, start_date): Always included, regardless of flags.  
- **Section b** (contact details): Always included, regardless of flags.  
- **Section c** (training details): Included **if** `cohort_training` is **true**.  
- **Section e** (relocation support): Included **if** both `cross_city_move` and `support_requested` are **true**.  

**Unresolved Alternatives:**  
- **Company equipment** (`company_equipment` = true) is not addressed in the final draft. No evidence confirms whether this requires a dedicated section (e.g., section d) or if it is handled elsewhere.  
- **Normally_remote** (`normally_remote` = false) did not influence section inclusion here, but its impact on other sections remains untested.  

**Excluded Possibilities:**  
- Sections not written (e.g., d for equipment) are not required in this case, but this does not rule out their necessity in other scenarios.  

**Limitations:**  
This instance cannot confirm whether sections are required **only** under these conditions or if other flag combinations (e.g., `normally_remote` = true) might alter inclusion rules. Alternative explanations (e.g., sections a/b being mandatory by policy) are preserved.
