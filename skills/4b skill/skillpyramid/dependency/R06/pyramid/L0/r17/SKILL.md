---
name: dependency-r06-r17
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The `aggregate` tool cannot be applied directly without first ensuring `mapped_rows` are available, as its use in this trajectory voided the candidate.  

**Observations:**  
- The `aggregate` operation failed (status: `candidate_void`) when executed, ending the order.  
- `mapped_rows` (required output) was never produced, as the trajectory skipped `map_lines` and attempted aggregation prematurely.  
- `account_index` was generated via `index_accounts`, but this alone was insufficient to satisfy the aggregation’s prerequisites.  

**Tested vs. Untested:**  
- **Ruled out:** Aggregation requires `mapped_rows` as a prerequisite. The failure confirms that `aggregate` cannot proceed without this output.  
- **Untested:** Whether expanding account/period/store groups (`expand_account`, `expand_period`, `expand_store`) first would resolve the aggregation issue. The trajectory did not test this alternative.  

**Alternative Explanations:**  
- The failure might stem from incorrect grouping keys in `aggregate`, not the absence of `mapped_rows`.  
- The `dictionary_attached` (present in starting stock) could have influenced mapping, but this was not verified.  

**Applicability:**  
- **Rule:** Always apply `map_lines` before `aggregate` to ensure `mapped_rows` are available.  
- **Unresolved Case:** The role of `expand_account`/`expand_period` in enabling aggregation remains unexplored.  

**Trajectory ID:** R17  
**Key Step:** Step 4 (`aggregate`) caused task failure due to missing `mapped_rows`.
