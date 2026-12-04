---
name: dependency-r09-r11
description: |
  Provisional Skill: **Expand Account Before Period**
---

### Provisional Skill: **Expand Account Before Period**

**Observations:**  
In trajectory R11, attempting to expand the period group (`expand_period`) failed irreversibly after indexing accounts and loading the dictionary but before expanding the account group. The available outputs at the time of failure included `account_index` and `dictionary_attached`, but not `account_expanded`. This establishes that **`expand_period` requires `account_expanded` to be present** as a prerequisite. The failure occurred because the account group was not yet expanded, violating a dependency implied by the tool's behavior.

**Untested Possibility:**  
Whether `expand_period` also depends on `store_expanded` or other outputs (e.g., `mapped_rows`) remains untested in this case. The evidence does not rule out additional prerequisites beyond `account_expanded`.

**Applicability:**  
This rule applies when the target deliverable requires `period_expanded` and the account group is nested or dependent on account-level processing. Prioritize `expand_account` before `expand_period` to avoid irreversible voiding.

**Unresolved Cases:**  
- Whether `expand_period` depends on other outputs (e.g., `store_expanded`) or if the failure was due to insufficient work units (though work units were sufficient here).  
- Whether `index_accounts` or `load_dictionary` alone are sufficient to enable `expand_period` (they are not, based on this case).  

**Cited Trajectory:**  
- **R11**: `expand_period` failed after `index_accounts` and `load_dictionary`, but before `expand_account`, confirming the dependency on `account_expanded`.
