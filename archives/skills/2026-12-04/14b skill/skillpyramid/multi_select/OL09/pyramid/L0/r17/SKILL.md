---
name: multi-select-ol09-r17
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Inclusions (from R17):**  
- **Sections a (Position/Start Date)** and **b (Contact Info)** are **always required** (included regardless of flags).  
- **Section d (Handover Details)** is included when **company_equipment is true** (equipment issued).  
- **Section e (Relocation Support)** is included when **cross_city_move and support_requested are both true** (employee relocating and requested support).  

**Evidence:**  
- In R17, `company_equipment: true` → section d was included.  
- `cross_city_move: true` and `support_requested: true` → section e was included.  
- Sections a and b were included unconditionally.  

**Untested Possibilities:**  
- Whether `normally_remote: false` (employee not remote) affects inclusion of other sections (e.g., remote-work-related sections).  
- Whether `cohort_training: false` excludes training-related sections (not tested here).  

**Excluded Possibilities:**  
- Sections not listed in the final draft (e.g., equipment details, training info) are **not required** under these conditions.  

**Note:** A single episode cannot confirm universal rules. For example, section d might also depend on other factors (e.g., `handover_method` specifics), but this case supports the above pattern.
