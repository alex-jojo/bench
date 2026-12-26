---
name: dependency-r05-r12
description: |
  Provisional Skill: Dictionary Attachment Precondition
---

### Provisional Skill: Dictionary Attachment Precondition

**Observed Rule**:  
Attaching the account dictionary (`load_dictionary`) requires the `account_index` output to be present. This is inferred from the trajectory where `load_dictionary` caused a void due to a missing prerequisite, and `account_index` was not among the initial available outputs.

**Applicability**:  
- **Required**: Before using `load_dictionary`, ensure `account_index` is generated via `index_accounts`.  
- **Context**: The starting_stock included `account_expanded` but not `account_index`, which was likely necessary for mapping dictionary entries to worksheet data.  

**Unresolved Cases**:  
- **Untested**: Whether `expand_account` (to generate `account_expanded`) is sufficient to enable `load_dictionary` without `index_accounts`. The trajectory did not test this path.  
- **Evidence Rules Out**: Using `load_dictionary` directly without `account_index` (as attempted in R12).  

**Alternative Explanations**:  
- The `account_expanded` output might implicitly provide indexing data, but this was not validated in the trajectory.  
- The failure in R12 could also stem from insufficient work units, but the terminal observation shows 4 work units remained, ruling this out.  

**Trajectory Reference**:  
- **R12**: `load_dictionary` failed with a void after 3 steps, confirming the missing `account_index` as a critical dependency.
