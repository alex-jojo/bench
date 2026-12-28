---
name: dependency-r08-r17
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
After loading the account dictionary (`load_dictionary`), the next required step is to assign reporting lines to source postings via `map_lines` to produce `mapped_rows`, the deliverable.  

**Observed Conditions:**  
- The trajectory failed when attempting to `aggregate` after loading the dictionary, resulting in a `candidate_void` (terminal failure).  
- `mapped_rows` was never produced, and the required output remained unmet.  
- `dictionary_attached` was successfully applied, but subsequent steps were invalid.  

**Tested Possibility:**  
Using `aggregate` immediately after `load_dictionary` is invalid in this context, as it voids the candidate (confirmed by the trajectory's terminal failure).  

**Untested Possibility:**  
Using `map_lines` after `load_dictionary` (instead of `aggregate`) could produce `mapped_rows` and satisfy the deliverable. This remains untested but is logically required given the target output.  

**Alternative Explanation:**  
The failure to produce `mapped_rows` may stem from missing prerequisites (e.g., unexpanded accounts or periods) before `map_lines`, but the trajectory did not address this. The `aggregate` step’s failure suggests that grouping keys (e.g., store, period) must be expanded first, though this was not explicitly tested.  

**Rule:**  
`map_lines` must precede `aggregate` when the deliverable is `mapped_rows`, but this is unconfirmed without further evidence.
