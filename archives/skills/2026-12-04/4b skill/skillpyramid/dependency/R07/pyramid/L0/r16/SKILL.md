---
name: dependency-r07-r16
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The `map_lines` tool requires the `account_index` to be available on the worksheet before execution. Without `account_index`, applying `map_lines` results in a candidate void, as evidenced by trajectory R16, where the operation failed due to missing prerequisites.  

**Observed Conditions:**  
- Trajectory R16 failed at step 4 when `map_lines` was applied, voiding the candidate.  
- At the time of the failure, `account_index` was not present in the available outputs (initially missing and unprocessed).  
- `dictionary_attached` was present, but `account_index` was absent, a critical prerequisite for `map_lines`.  

**Tested vs. Untested Possibilities:**  
- **Ruled out:** `map_lines` can be applied without `account_index` (the failure in R16 confirms this is invalid).  
- **Untested:** Whether `account_index` is strictly required or if alternative dependencies (e.g., `source_rows` or `store_expanded`) could suffice. The evidence does not resolve this.  

**Alternative Explanations:**  
- The failure might stem from a missing prerequisite unrelated to `account_index`, but the available outputs at the time of the step (e.g., `source_rows`, `dictionary_attached`) do not align with `map_lines`’s documented behavior.  
- The void could also result from a conflict between `map_lines` and other unprocessed tools (e.g., `index_accounts`), though this is not explicitly confirmed.  

**Applicability:**  
- The rule applies to any use of `map_lines` when `account_index` is not present.  
- The untested case requires further trajectories to validate whether `account_index` is non-negotiable or if other conditions (e.g., `source_rows` or `store_expanded`) could substitute.
