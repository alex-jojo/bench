---
name: multi-select-ol04-r18
description: |
  Provisional Skill: Section Inclusion Based on Work Order Attributes
---

### Provisional Skill: Section Inclusion Based on Work Order Attributes

**Supported Rules:**  
- **Sections `a`, `b`, and `c` are required** when the work order includes a training session (`cohort_training: true`) and provides reference data for position, start date, contact details, and training information.  
  - *Evidence:* In trajectory `R18`, these sections were included and contributed to `task_success: true`.  
- **Section `c` (training details)** is conditionally required when `cohort_training: true`.  
  - *Observation:* The training session (`TR-9501`) and date (`2027-12-08`) were explicitly included in the draft.  

**Unresolved Alternatives:**  
- **Company equipment (`company_equipment: true`)** and **relocation support (`support_requested: false`)** are not tied to any sections in this instance.  
  - *Possibility:* Other sections (not shown in this trajectory) may be required for these attributes.  
  - *Exclusion:* No evidence rules out their relevance to the letter structure.  

**Applicability:**  
This skill applies to work orders with `cohort_training: true` and reference data for position, contact, and training. It does not address scenarios involving `company_equipment`, `cross_city_move`, or `normally_remote` attributes, which remain untested in this case.  

**Caveat:**  
A single successful episode cannot establish universal rules. For example, `company_equipment: true` might require additional sections in other cases, but this trajectory provides no evidence for or against that.
