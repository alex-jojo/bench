---
name: multi-select-ol02-r19
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Observed Rule:**  
When `cross_city_move` is **true** and `support_requested` is **true**, **section e** (relocation details) is included in the letter. This is supported by trajectory **R19**, where both flags were true, and section e was written with correct fields (`relocation_contact`, `relocation_deadline`).

**Other Inclusions:**  
- **Sections a (position/start date), b (contact info), and d (handover method/date)** were included in R19 regardless of flag values. These may be universally required sections for all onboarding letters.  
- **Section c (training details)** and **section f (equipment)** were not written in R19, even though `cohort_training` and `company_equipment` were true. This leaves their inclusion rules unresolved.

**Untested Possibilities:**  
- Whether `cohort_training` (true in R19) requires a section for training details (e.g., `training_session`, `training_date`).  
- Whether `company_equipment` (true in R19) requires a section about issued equipment.  

**Excluded Possibilities:**  
- The evidence in R19 does not support or rule out the idea that `normally_remote` (false in R19) affects section inclusion. No section related to remote work was written, but this may be unrelated to the flags.  

**Note:** A single example cannot establish universal rules. Further episodes are needed to confirm dependencies for sections c, f, and others.
