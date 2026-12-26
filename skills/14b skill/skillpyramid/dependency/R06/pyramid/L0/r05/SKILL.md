---
name: dependency-r06-r05
description: |
  Provisional Skill: **Index Accounts, Expand Store, Map Lines for Reporting-Line Detail**
---

### Provisional Skill: **Index Accounts, Expand Store, Map Lines for Reporting-Line Detail**

**Supported Rules:**  
- To deliver `mapped_rows` (required output), **`index_accounts`** must be performed first to link source accounts to supplier records.  
- **`expand_store`** is necessary to expose `source_rows`, a prerequisite for **`map_lines`** (which produces `mapped_rows`).  
- **`map_lines`** must follow these steps to assign reporting lines to postings.  

**Applicability:**  
- This sequence applies when the worksheet lacks `source_rows` (as in trajectory R05, where `expand_store` was required to unlock them).  
- **`index_accounts`** and **`expand_store`** are critical here, but other expansions (e.g., `expand_account`) may be redundant if their outputs are already in `starting_stock`.  

**Unresolved Cases:**  
- Whether **`index_accounts`** is always required if `account_index` is not in `starting_stock` (trajectory R05 confirms it is).  
- If alternative paths (e.g., reusing existing `source_rows` without `expand_store`) could achieve the same result in other scenarios.  

**Evidence from R05:**  
- **`index_accounts`** → unlocked `account_index` (needed for mapping).  
- **`expand_store`** → exposed `source_rows`, enabling **`map_lines`**.  
- **`map_lines`** → produced `mapped_rows`, satisfying the deliverable.  

**Untested Possibilities:**  
- Could **`map_lines`** succeed without **`index_accounts`** if `account_index` is already present?  
- Might **`expand_period`** or **`expand_account`** ever be required for this task?  

**Note:** A single trajectory cannot confirm universal rules (e.g., "always expand store first"). Alternative explanations (e.g., different expansion orders) remain plausible.
