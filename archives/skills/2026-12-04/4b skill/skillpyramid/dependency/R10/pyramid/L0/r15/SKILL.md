---
name: dependency-r10-r15
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The tool `map_lines` requires the presence of `source_rows` to assign reporting lines to original postings. In this trajectory, `source_rows` was missing when `map_lines` was applied, leading to a candidate void.  

**Observations:**  
- The `map_lines` step failed with `candidate_void` (irreversible failure), confirming that `source_rows` was not available at the time.  
- The `available_outputs` at the step included only `base_worksheet`, `dictionary_attached`, `period_expanded`, and `store_expanded`, but not `source_rows`, which is a prerequisite for `map_lines`.  

**Tested Possibility (Ruled Out):**  
`map_lines` could be applied successfully without `source_rows`.  
**Untested Possibility:**  
`source_rows` might be generated through an alternative process (e.g., via `expand_account` or `index_accounts`) if not explicitly provided, but this was not explored in this trajectory.  

**Alternative Explanation:**  
The failure could also result from misalignment between the dictionary (`dictionary_attached`) and the data structure, but the missing `source_rows` is the most directly supported cause.  

**Applicability:**  
This skill applies to scenarios where `map_lines` is used, and `source_rows` is not explicitly available or generated prior to its application.
