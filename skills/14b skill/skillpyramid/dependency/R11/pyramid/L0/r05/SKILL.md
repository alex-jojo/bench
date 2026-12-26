---
name: dependency-r11-r05
description: |
  Provisional Skill: **Map Lines After Period Expansion for Reporting-Line Detail**
---

### Provisional Skill: **Map Lines After Period Expansion for Reporting-Line Detail**

**Supported Rules:**  
- When the deliverable requires `mapped_rows` (e.g., "Reporting-line detail"), **expand the period group** first to unlock `source_rows`, which are prerequisites for `map_lines`.  
- **Index accounts** (`index_accounts`) must be performed before mapping if the `account_index` is not already present in `starting_stock`.  
- **Avoid expanding store or account groups** unless explicitly required by missing outputs (e.g., `store_expanded` or `account_expanded` are already in `starting_stock`).  

**Applicability:**  
This sequence was validated in trajectory **R05** (successful task). The steps `index_accounts → expand_period → map_lines → publish` achieved the target output `mapped_rows` with minimal calls.  

**Unresolved Cases:**  
- **Untested possibility:** Could `expand_account` or `load_dictionary` also unlock prerequisites for `map_lines`? (Not ruled out here, as this trajectory did not test alternatives.)  
- **Evidence rules out:** Expanding `store` or `account` groups was unnecessary here, as their outputs were already present in `starting_stock`.  

**Alternative Explanations:**  
- If `source_rows` were missing due to a different cause (e.g., unexpanded period), the same rule applies. However, other configurations (e.g., missing `account_index`) might require `index_accounts` before mapping.  

**Cited Trajectory:** R05 (terminal task_success, 4/4 steps correct).
