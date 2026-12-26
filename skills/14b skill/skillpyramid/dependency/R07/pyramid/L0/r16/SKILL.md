---
name: dependency-r07-r16
description: |
  Provisional Skill: Index Accounts Before Mapping Lines
---

### Provisional Skill: Index Accounts Before Mapping Lines

**Supported Rule:**  
To successfully execute `map_lines`, the `index_accounts` operation must be completed first. This is required to establish the batch index linking source accounts to supplier records, which is a prerequisite for assigning reporting lines to postings.

**Applicability:**  
- **Established by Observations (Trajectory R16):**  
  - The `map_lines` action failed (causing `candidate_void`) despite `source_rows` being available after `expand_store`. This indicates that `map_lines` depends on prerequisites beyond just `source_rows`.  
  - The `index_accounts` output was missing in the available outputs at the time of the failed `map_lines` attempt, suggesting it was never executed.  

- **Evidence Rules Out:**  
  - Directly applying `map_lines` without first completing `index_accounts` is invalid. The failure in R16 confirms this dependency.  

- **Untested Possibilities:**  
  - Whether `expand_account` or `load_dictionary` alone could resolve the missing prerequisite for `map_lines` (though `dictionary_attached` was present, the missing `account_index` remains unresolved).  
  - If `index_accounts` could be skipped if `account_expanded` (from starting_stock) already provides sufficient linkage (this is untested and speculative).  

**Unresolved Cases:**  
- The exact relationship between `account_expanded` (from starting_stock) and `index_accounts` is unclear. It is unknown whether `account_expanded` alone satisfies the prerequisite for `map_lines` or if `index_accounts` is strictly required.  
- No evidence confirms whether `index_accounts` is redundant if `account_expanded` is already present.  

**Actionable Insight:**  
Always prioritize `index_accounts` before `map_lines` to avoid voiding the candidate. Reuse `account_expanded` (from starting_stock) if it satisfies the index linkage, but explicitly verify this dependency if `index_accounts` is not already completed.
