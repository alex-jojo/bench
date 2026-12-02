---
name: dependency-r12-r16
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that applying the `map_lines` tool after `index_accounts` and `expand_period` results in a **candidate void** (terminal failure), even when prerequisites like `source_rows` and `period_expanded` are present. This rules out the possibility of using `map_lines` in this context, as it permanently voids the only candidate and ends the order.  

**Observations:**  
- **Tested Rule:** `map_lines` fails when applied after `index_accounts` and `expand_period`, regardless of available outputs like `source_rows` or `period_expanded`.  
- **Evidence Rules Out:** `map_lines` cannot be used to generate `mapped_rows` when the required output is `store_totals` (via `aggregate`), as it causes irreversible failure.  
- **Untested Possibility:** Whether `map_lines` could be valid in a different scenario (e.g., when `store_totals` is not the target) remains unexplored.  
- **Alternative Explanation:** The failure may stem from a missing prerequisite not explicitly listed (e.g., `store_expanded` or `account_index`), but the trajectory confirms these are present.  

**Applicability:**  
This skill applies to cases where `map_lines` is attempted after `index_accounts` and `expand_period` when the deliverable requires `store_totals` (not `mapped_rows`). Reuse of `aggregate` is recommended instead.  

**Trajectory ID:** R16  
**Key Step:** Step 4 (`map_lines`) caused a candidate void, confirming its invalidity in this context.
