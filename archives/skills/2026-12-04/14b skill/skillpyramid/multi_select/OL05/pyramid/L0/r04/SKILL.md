---
name: multi-select-ol05-r04
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
Include sections **a**, **b**, **c**, **d**, and **f** when the work order contains corresponding fields in the reference, as determined by the presence of specific attributes.  

- **Section a** (position, start_date): Always required (observed in all cases).  
- **Section b** (contact_name, contact_email): Always required (observed in all cases).  
- **Section c** (training_session, training_date): Required if `cohort_training` is **true** (Trajectory R04: `cohort_training=true` → section c included).  
- **Section d** (handover_method, handover_date): Required if `company_equipment` is **true** (Trajectory R04: `company_equipment=true` → section d included).  
- **Section f** (access_slot): Required if `normally_remote` is **true** (Trajectory R04: `normally_remote=true` → section f included).  

**Exclusions:**  
- Sections for relocation support (e.g., `relocation_contact`, `relocation_deadline`) are **not required** when `cross_city_move` is **false** (Trajectory R04: `cross_city_move=false` → no relocation section included).  
- `support_requested=true` does not trigger additional sections in this case (no section for relocation support was written, though the reference included `relocation_contact`).  

**Unresolved Alternatives:**  
- Whether `support_requested=true` independently requires a section (not tested here).  
- Whether other sections (e.g., benefits, referral codes) are conditionally required based on attributes (not observed in this trajectory).  

**Evidence:**  
- Trajectory R04: Task success with sections a, b, c, d, f included.  
- Flags `cohort_training`, `company_equipment`, and `normally_remote` were **true**, aligning with the inclusion of sections c, d, and f.  
- Flags `cross_city_move=false` and `support_requested=true` did not trigger exclusion or inclusion of untested sections.  

**Applicability:**  
This rule applies when the work order’s reference contains fields matching the sections and the attributes align with the inclusion logic above.
