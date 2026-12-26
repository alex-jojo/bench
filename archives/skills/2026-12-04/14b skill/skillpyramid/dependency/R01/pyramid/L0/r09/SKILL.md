---
name: dependency-r01-r09
description: |
  Provisional Skill: Account Index Handoff Workflow
---

### Provisional Skill: Account Index Handoff Workflow

**Supported Rule:**  
To deliver the `account_index` output, **expanding the account group** (`expand_account`) is a prerequisite for **indexing accounts** (`index_accounts`). This sequence ensures the necessary source data is accessible before building the batch index.

**Applicability:**  
- **Observations Establish:** In trajectory R09, `expand_account` was required to generate `account_expanded`, which was a prerequisite for `index_accounts` to produce `account_index`. The successful publication confirms this dependency.  
- **Untested Possibility:** Whether alternative expansions (e.g., `expand_store` or `expand_period`) could also unlock the required data for `index_accounts` (unlikely, given the task's focus on account codes).  
- **Evidence Rules Out:** The need for `map_lines` or `aggregate` in this specific case, as the deliverable (`account_index`) does not depend on mapping or aggregation.  

**Unresolved Cases:**  
- Whether `expand_account` is universally required for `index_accounts` across all work orders (this instance only confirms it for account-indexing tasks).  
- If `account_expanded` could be bypassed via other means (e.g., preloaded data).  

**Trajectory Reference:**  
- R09: `expand_account` → `index_accounts` → `publish` (successful).  
- Initial missing outputs: `account_expanded` (resolved by `expand_account`).  

**Alternative Explanations:**  
- If the supplier’s batch already included `account_expanded`, `expand_account` might be skipped. However, this instance’s initial state lacked it.
