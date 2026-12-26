---
name: multi-select-ol11-r11
description: |
  Provisional Skill: Section Inclusion Based on Work Order Flags
---

### Provisional Skill: Section Inclusion Based on Work Order Flags

**Observations from Trajectory R11:**  
- The draft included sections **a**, **b**, **d**, and **f** but failed due to **duplicate section a** and **missing required sections** (e.g., no section for company equipment or relocation support).  
- The work order flags indicate:  
  - `company_equipment: true` (equipment issuance required).  
  - `support_requested: true` (relocation support needed).  
  - `normally_remote: true` (remote work typical).  
  - `cross_city_move: false` (no relocation).  

**Established Rules:**  
1. **Duplicate sections are invalid** (e.g., writing section **a** twice in R11 caused failure despite correct field values).  
2. **Sections must be included based on work order flags**:  
   - `company_equipment: true` → Include a section detailing equipment issuance (likely section **c**).  
   - `support_requested: true` → Include a section for relocation support (likely section **e**).  
   - `normally_remote: true` → Exclude on-site training sections (e.g., section **g** if it exists).  

**Untested Possibilities vs. Excluded Cases:**  
- **Untested**: Whether `normally_remote: true` affects the inclusion of remote-work-specific sections (e.g., section **h** for remote setup).  
- **Excluded**: Sections tied to `cross_city_move: false` (e.g., relocation logistics) are not required.  

**Alternative Explanations:**  
- The catalog may require sections **c** and **e** to be included **only if** their fields are explicitly provided in the work order (e.g., `relocation_contact` or `equipment_list`). However, R11’s failure suggests these sections were omitted despite applicable flags.  

**Actionable Skill:**  
Always verify required sections against work order flags. Write sections **c** (equipment) and **e** (relocation support) when their corresponding flags are `true`. Avoid duplicates and ensure all required sections are included **once** with correct fields.  

**Cited Evidence:**  
- Trajectory R11: Duplicate section **a** and missing sections **c**/**e** caused failure.  
- Work order flags: `company_equipment: true`, `support_requested: true`.
