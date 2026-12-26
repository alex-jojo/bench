---
name: multi-select-ol12-r13
description: |
  Provisional Skill: Section Inclusion Based on Work Order Flags
---

### Provisional Skill: Section Inclusion Based on Work Order Flags

**Supported Rules:**
- **Section `c` (Company Equipment Issuance):** Required when `company_equipment` is **true**.  
  *Evidence:* In this episode, `company_equipment: true` but Section `c` was omitted. The draft failed despite correct fields in Sections `a`, `b`, `d`, `e`, indicating missing required sections.  
- **Section `f` (Relocation Support):** Required when `cross_city_move: true` **and** `support_requested: true`.  
  *Evidence:* Both flags were true here, yet Section `f` was absent. The task failure aligns with this omission.  
- **Section `g` (Remote Work Setup):** Required when `normally_remote: true`.  
  *Evidence:* `normally_remote: true` in this case, but Section `g` was not included.  

**Unresolved Alternatives:**  
- The policy allows sections to depend on **at most two attributes**. No evidence here confirms whether combinations like `cohort_training` or `training_date` influence other sections.  
- The absence of Sections `c`, `f`, and `g` in this draft (with `task_success: false`) suggests they are required under the observed conditions, but the catalog’s full mapping of section IDs to attributes remains unspecified.  

**Cited Trajectory:**  
- Episode `R13` shows correct fields in Sections `a`, `b`, `d`, `e` but failed due to missing sections tied to `company_equipment`, `cross_city_move`, and `normally_remote`.  

**Applicability:**  
Future drafts must include Sections `c`, `f`, and `g` under the observed flag combinations. Other sections (e.g., training details, handover) may depend on different attributes not tested here.
