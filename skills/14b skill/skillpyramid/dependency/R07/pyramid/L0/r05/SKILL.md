---
name: dependency-r07-r05
description: |
  Provisional Skill: **Index Accounts, Expand Store, Map Lines, Publish**
---

### Provisional Skill: **Index Accounts, Expand Store, Map Lines, Publish**

**Supported Rules:**  
- **Index accounts** (`index_accounts`) must precede **mapping lines** (`map_lines`) to ensure account records are indexed for assignment.  
- **Expand store** (`expand_store`) is required to expose `source_rows` needed as input for `map_lines`.  
- **Map lines** (`map_lines`) directly produces the required `mapped_rows` deliverable.  
- **Publish** (`publish`) is valid once `mapped_rows` is available and no further processing is needed.  

**Applicability:**  
This sequence applies when the target is to assign reporting lines to postings (`mapped_rows`), and the initial worksheet includes `account_expanded`, `period_expanded`, and `dictionary_attached` but lacks `source_rows` and `account_index`.  

**Unresolved Cases:**  
- Whether `expand_account` or `expand_period` is ever required for this task (not needed here, but untested).  
- Alternative orders of `index_accounts` and `expand_store` (e.g., could `expand_store` precede `index_accounts`? Unconfirmed).  

**Evidence from Trajectory R05:**  
- `index_accounts` → `account_index` (prerequisite for mapping).  
- `expand_store` → `source_rows` (input for `map_lines`).  
- `map_lines` → `mapped_rows` (delivered via `publish`).  
- No need for `aggregate` or `load_dictionary` in this case.  

**Untested Possibility:**  
- Could `expand_account` or `expand_period` be omitted if their expansions are already implicit in the base worksheet? (Not ruled out here.)  

**Ruled Out by Evidence:**  
- Expanding account/period groups is unnecessary for this task when `account_expanded` and `period_expanded` are already present in the starting stock.
