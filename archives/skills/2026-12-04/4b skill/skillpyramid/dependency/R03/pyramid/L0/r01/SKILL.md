---
name: dependency-r03-r01
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
When the required output is `store_expanded`, the correct action is to first **expand the store** (`expand_store`) to materialize the store key on records.  

**Observations Establish:**  
- The trajectory confirms that `store_expanded` was achieved by applying `expand_store` (step 2), which directly produces the required output.  
- The terminal success (`task_success`: true) validates that `store_expanded` meets the deliverable criteria.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Ruled-Out:** Using `aggregate` or `map_lines` would not produce `store_expanded` (as per tool descriptions). The required output is explicitly tied to `expand_store`.  
- **Untested:** Could `expand_account` or `expand_period` indirectly enable `store_expanded`? The trajectory does not explore this, so it remains unverified.  

**Alternative Explanation:**  
The success of `publish` (step 4) depends on `store_expanded` being present, which was achieved via `expand_store`. Other tools like `index_accounts` or `load_dictionary` are not required here, as the deliverable is purely about expanding the store group.  

**Applicability:**  
This skill applies to work orders requiring `store_expanded` as a deliverable, ensuring the correct tool is used first to materialize the store key.
