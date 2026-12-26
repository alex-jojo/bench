---
name: dependency-r01-r10
description: |
  Provisional Skill: **Account Mapping Workflow**
---

### Provisional Skill: **Account Mapping Workflow**

**Supported Rule**:  
When the deliverable requires assigning reporting lines to source accounts (`mapped_rows`), the sequence **`expand_account` → `load_dictionary` → `map_lines`** is necessary to prepare and apply the mapping. This is supported by trajectory **R10**, where these steps generated the required output and enabled successful publication.

**Applicability**:  
- **Prerequisites**: The worksheet must already contain `account_index` (from starting_stock) and `period_expanded` (as in R10).  
- **Dependencies**: `expand_account` unlocks `source_rows`, which are required for `map_lines`. `load_dictionary` provides the reference data for mapping.  

**Unresolved Cases**:  
- Whether `expand_store` or `load_dictionary` can be reordered (e.g., loading the dictionary before expanding accounts) is untested here.  
- The necessity of `expand_period` or `aggregate` in similar workflows remains unproven, as they were unused in this case.  

**Observations from R10**:  
- `expand_account` and `load_dictionary` enabled `map_lines` to produce `mapped_rows`, fulfilling the deliverable.  
- The evidence rules out the need for `aggregate` or `expand_period` in this specific task.  

**Alternative Explanations**:  
- If `source_rows` were already available without `expand_account`, the mapping step might bypass account expansion. However, this case confirms the current workflow.
