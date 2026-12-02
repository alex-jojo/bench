---
name: multi-select-ol01-r17
description: |
  Provisional Skill: Section Inclusion Based on Mandatory Fields
---

### Provisional Skill: Section Inclusion Based on Mandatory Fields

**Supported Rules:**
- **Sections `a`, `b`, and `d` are required when the work order includes fields for position/start date, contact information, and handover method/date.**  
  *Evidence:* In trajectory **R17**, these sections were included and the task succeeded. The draft contained exactly these sections with correct fields, and submission was successful. The reference data explicitly provided values for these fields, aligning with the observed inclusion.

- **Sections unrelated to position, contact, or handover (e.g., equipment, relocation, training) are excluded unless explicitly triggered by flags.**  
  *Evidence:* Despite `company_equipment` being `true` and `cross_city_move` being `true`, no equipment or relocation sections were included. The task still succeeded, indicating these sections are not universally required. The absence of fields like `equipment_details` or `relocation_support` in the reference data further supports this exclusion.

**Unresolved Alternatives:**
- **Conditional inclusion of other sections (e.g., training, equipment) remains untested.**  
  *Observation:* The `cohort_training` flag was `false`, and no training section was added. However, if `cohort_training` were `true`, it is unclear whether a training section would be required. Similarly, `company_equipment` being `true` does not guarantee an equipment section is needed, as no such section was included here. These cases require further testing.

**Caveats:**
- A single successful episode cannot confirm universal rules. For example, `cross_city_move` being `true` might require relocation sections in other cases, but this instance does not test that.  
- The absence of a section does not prove it is never required; it only indicates it was not needed here.  

**Trajectory ID:** R17  
**Key Observations:** Task success with sections `a`, `b`, and `d` only; exclusion of equipment and relocation sections despite relevant flags.
