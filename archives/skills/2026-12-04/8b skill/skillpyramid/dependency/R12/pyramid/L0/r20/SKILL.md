---
name: dependency-r12-r20
description: |
  Provisional Skill: **Early Publication of Source Rows**
---

### Provisional Skill: **Early Publication of Source Rows**

**Supported Rules:**  
1. **Load the dictionary** (`load_dictionary`) is a prerequisite for subsequent operations.  
2. **Expand store and period groups** (`expand_store`, `expand_period`) are required to unlock `source_rows`.  
3. **Publishing `source_rows`** is valid after `expand_store` and `expand_period` if the deliverable is met.  

**Applicability:**  
- This applies when the target deliverable is `source_rows` and the required grouping keys (store, period) are explicitly needed.  
- The `source_rows` output becomes available after expanding the outermost groups (`store_expanded`, `period_expanded`).  

**Unresolved Cases:**  
- **Untested possibility:** Whether `map_lines` or `aggregate` is required for `source_rows` in other contexts.  
- **Evidence rules out:** Using `map_lines` or `aggregate` in this instance, as they were unnecessary for the rejected publication.  

**Observations:**  
- Trajectory `R20` shows `source_rows` becomes available after `expand_period` (step 3), but publication was rejected due to subsequent steps (`map_lines`, `aggregate`).  
- The terminal outcome indicates the deliverable was not fully met, suggesting `source_rows` alone may not suffice without additional processing, but this is unconfirmed.  

**Alternative Explanations:**  
- The rejection might stem from missing prerequisites (e.g., `dictionary_attached` not being used before `expand_store`/`expand_period`).  
- The `source_rows` might require further mapping or aggregation, but this is not validated in the trajectory.  

**Key Takeaway:**  
Directly publishing `source_rows` after loading the dictionary and expanding store/period groups is a viable strategy, but additional steps may be required in other scenarios.
