---
name: dependency-r02-r16
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The observations establish that applying `map_lines` after `load_dictionary` and `expand_account` results in a candidate void, ruling out the possibility of using `map_lines` in this sequence without prior aggregation.  

**Rules Established:**  
- **Ruled Out:** `map_lines` cannot be applied directly after `load_dictionary` and `expand_account` without aggregation, as it voids the candidate (trajectory `R16`, step 4).  
- **Untested Possibility:** Whether `map_lines` can succeed if `aggregate` is performed before `map_lines` (sequence: `expand_account`, `load_dictionary`, `aggregate`, `map_lines`).  

**Alternative Explanations:**  
- The failure could stem from incomplete data mapping (e.g., `source_rows` not properly aligned with the dictionary).  
- The void might result from a missing prerequisite in `map_lines` (e.g., `store_expanded` or `period_expanded` not fully resolved).  

**Applicability:**  
This skill applies to workflows requiring `map_lines` after dictionary loading but before aggregation, emphasizing the necessity of `aggregate` to ensure valid mapping. Unresolved cases involve verifying whether `aggregate` resolves underlying data conflicts.
