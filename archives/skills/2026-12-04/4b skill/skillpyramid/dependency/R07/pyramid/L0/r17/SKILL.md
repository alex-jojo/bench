---
name: dependency-r07-r17
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that the `aggregate` tool cannot replace the `map_lines` tool for producing the required output (`mapped_rows`). Using `aggregate` without first mapping lines leads to a candidate void, as demonstrated in trajectory `R17` (step 4).  

**Observed Rules:**  
- **Tested:** The `aggregate` tool requires valid input (e.g., `mapped_rows`) to produce `store_totals`, but it cannot generate `mapped_rows` directly.  
- **Rules Out:** The `aggregate` tool is not applicable for assigning reporting lines to source accounts, as its purpose is to compute totals, not map lines.  

**Untested Possibility:**  
Could `map_lines` be bypassed entirely if `source_rows` already contain the necessary reporting line data? The evidence does not confirm or deny this, as the trajectory did not attempt it.  

**Alternative Explanations:**  
- The failure in `R17` might result from missing prerequisites (e.g., `dictionary_attached` not being used with `map_lines`).  
- The `aggregate` tool’s failure could stem from invalid grouping keys, not the tool itself.  

**Applicability:**  
This skill applies to work orders requiring `mapped_rows` as a deliverable, where `map_lines` must be used explicitly. Avoid using `aggregate` without prior mapping.
