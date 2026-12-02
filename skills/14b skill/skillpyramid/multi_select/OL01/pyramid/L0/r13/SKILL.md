---
name: multi-select-ol01-r13
description: |
  Provisional Skill: Section Inclusion Based on Work Order Flags
---

### Provisional Skill: Section Inclusion Based on Work Order Flags

**Supported Rules (from R13):**  
- **Sections a, b, c, d** are included when their corresponding fields (position, start_date, contact details, training info, handover details) are present in the work order.  
- **Cohort training (cohort_training: true)** triggers inclusion of section **c** (training_session and training_date).  
- **Company equipment (company_equipment: true)** may correlate with handover details (section d), but this link is not definitively confirmed here.  

**Unresolved Alternatives:**  
- **Cross_city_move: true** and **support_requested: false** do not trigger a section for relocation support (e.g., no section with `relocation_contact` or `relocation_deadline`). This suggests such sections may only be required if `support_requested: true`, but this remains untested.  
- **Normally_remote: false** (onsite work) does not exclude sections a–d, but it is unclear if remote work would omit any sections.  

**Evidence:**  
- R13’s successful draft included sections a–d with correct fields, aligning with the work order’s data.  
- No reward was given for submission (submit call had `reward: 0`), but task success was achieved.  

**Limitations:**  
- A single episode cannot confirm always/never rules. For example, section d’s inclusion might depend on `company_equipment` or other factors not tested here.  
- Alternative explanations (e.g., handover details are always required) remain plausible.
