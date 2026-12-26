---
name: dependency-r07-r13
description: |
  Provisional Skill: Prerequisite Validation for Expansion Operations
---

### Provisional Skill: Prerequisite Validation for Expansion Operations

**Supported Rule:**  
Expanding a store group (`expand_store`) requires prerequisite data (e.g., `source_rows`) to be present on the worksheet. Attempting `expand_store` without these prerequisites voids the candidate and ends the order.

**Applicability:**  
- **Established by Observations (Trajectory R13):**  
  - After `expand_period` (which produced `period_expanded`), the agent attempted `expand_store` but triggered a `candidate_void`.  
  - The `available_outputs` at that step included only `base_worksheet`, `dictionary_attached`, and `period_expanded`—no `source_rows` or `mapped_rows`, which are typically prerequisites for store expansion.  
  - This confirms that `expand_store` cannot proceed without prior data preparation (e.g., mapping lines or indexing accounts).  

- **Untested Possibilities:**  
  - Whether `expand_account` or `index_accounts` (which might generate `account_index` or `account_expanded`) could indirectly enable `expand_store` by fulfilling hidden dependencies.  
  - Whether `map_lines` (producing `mapped_rows`) could be a direct prerequisite for `expand_store`.  

- **Evidence-Ruled-Out Cases:**  
  - The assumption that `expand_period` alone suffices to enable `expand_store` is invalid.  
  - The assumption that `expand_store` can proceed without `source_rows` or `mapped_rows` is invalid.  

**Unresolved Cases:**  
- The exact dependency graph between `expand_account`, `index_accounts`, `map_lines`, and `expand_store` remains untested.  
- Whether `dictionary_attached` or `base_worksheet` alone could satisfy prerequisites for `expand_store` is unknown.  

**Actionable Insight:**  
Prioritize verifying prerequisites (e.g., `source_rows`, `mapped_rows`) before attempting `expand_store`. If missing, consider interleaving `map_lines` or `index_accounts` to generate required outputs.
