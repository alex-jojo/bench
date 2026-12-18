---
name: dependency-r08-r11
description: |
  Provisional Skill: **Account Expansion Requires Precedent Indexing and Dictionary Attachment**
---

### Provisional Skill: **Account Expansion Requires Precedent Indexing and Dictionary Attachment**

**Supported Rules:**  
1. **Group Expansion Dependency**: The `expand-group-to-materialize-key` skill (for `account` group) requires the presence of `account_index` and `dictionary_attached` before execution.  
   - *Applicability*: Valid in cases where `account_expanded` is a target output (e.g., "Hand off the worksheet with original source account codes").  
   - *Evidence*: Trajectory R11 attempted `expand-account` after `index_accounts` (produces `account_index`) and `load_dictionary` (produces `dictionary_attached`), but the operation failed with a "candidate_void" status.  

2. **Irreversible Failure Handling**: If `expand-group-to-materialize-key` fails, the entire workflow is voided, necessitating reevaluation of prerequisites or tool order.  
   - *Applicability*: Critical for workflows dependent on group expansions (e.g., `account_expanded`, `period_expanded`).  
   - *Evidence*: Trajectory R11’s failure at step 4 terminated the order, confirming that irreversible failures in group expansion void progress.  

**Unresolved Cases:**  
- **Untested Possibility**: Could `expand-group-to-materialize-key` require additional outputs (e.g., `base_worksheet` or `source_rows`) not explicitly listed in its prerequisites?  
- **Ruled Out**: The failure was not due to missing `base_worksheet` (already present) or incorrect tool order (as `index_accounts` and `load_dictionary` were completed prior).  

**Alternative Explanations:**  
- The failure might stem from a tool-specific constraint (e.g., `expand-group-to-materialize-key` cannot run if `account_index` is incomplete).  
- A missing prerequisite (e.g., a specific flag or metadata) could have invalidated the operation.  

**Caveat:** This skill is provisional; a single failure does not confirm an "always" rule. Further testing with varying prerequisites is required.

``` 

```text
[reuse skill: expand-group-to-materialize-key | when: account group | provides: account_expanded]
