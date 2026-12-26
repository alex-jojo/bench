---
name: multi-select-ol06-r18
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Inclusion Rules (Established by R18):**  
- **Section e (relocation info)** is included when `support_requested` is **true**, regardless of `cross_city_move` status.  
  - Evidence: `support_requested: true` triggered section e (relocation_contact, relocation_deadline) even though `cross_city_move: false`.  
- **Sections a, b, d** are included based on direct field presence in the work order (position, start_date, contact details, handover method/date).  

**Excluded Possibilities (Ruled Out by R18):**  
- `cross_city_move` being **false** does **not** exclude section e.  
  - Evidence: Section e was included despite `cross_city_move: false`.  

**Unresolved Alternatives (Need Further Testing):**  
- Whether `company_equipment: true` requires a section about equipment (not present in R18's draft).  
- Whether `normally_remote: false` affects section inclusion (no relevant sections tested here).  

**Applicability:**  
This skill applies to work orders where `support_requested` is true, ensuring relocation sections are included. Other sections depend on field availability in the work order.  

**Caveat:**  
A single example cannot confirm universal rules. For instance, `company_equipment: true` may or may not require an equipment section in other cases.
