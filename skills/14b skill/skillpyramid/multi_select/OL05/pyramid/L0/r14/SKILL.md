---
name: multi-select-ol05-r14
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Established Inclusions (Evidence from R14):**  
- **Sections `a` (Position/Start Date)** and **`b` (Contact Info)** are **always required**, regardless of flags.  
- **Section `f` (Access Slot)** is included when **`normally_remote` is true** (as in this case).  

**Excluded Possibilities (Evidence from R14):**  
- **Relocation support sections** (e.g., relocation contact, deadlines) are **not included** when **`support_requested` is false**, even if **`cross_city_move` is true**.  

**Unresolved Alternatives:**  
- The inclusion of **section `f`** may depend on **both `normally_remote` and `company_equipment`**, but this case only confirms `normally_remote` is true.  
- Other sections (e.g., training details, equipment) are not tested here and may depend on other flag combinations.  

**Policy Note:** A single episode cannot confirm universal rules. For example, `normally_remote` might also trigger equipment-related sections in other cases. Always verify with additional data.  

**Cited Evidence:**  
- R14: `normally_remote` = true → section `f` included.  
- R14: `support_requested` = false → no relocation sections.  
- R14: `cohort_training` = false, `company_equipment` = false → no training/equipment sections.
