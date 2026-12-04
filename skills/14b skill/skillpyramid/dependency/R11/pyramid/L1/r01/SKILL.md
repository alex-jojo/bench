---
name: dependency-r11-r01
description: |
  Provisional Skill: Account Expansion for Materialization with Index Reuse
---

### Provisional Skill: Account Expansion for Materialization with Index Reuse

**Supported Rule:**  
When the required deliverable is `account_expanded`, the `expand_account` tool suffices to fulfill the target. This was confirmed in trajectory **R01**, where `expand_account` produced the required output and enabled successful publication. This skill now delegates to `apply-index-accounts-tool` to ensure index generation is available for downstream workflows.

**Applicability:**  
- **Prerequisite:** The worksheet must contain the supplier's batch (`starting_stock`) and the account dictionary (`dictionary_attached`).  
- **Observation:** The `account_expanded` output was absent initially but became available after applying `expand_account`.  
- **Efficiency:** This step requires **1 call** and **1 work unit**, meeting the "fewest calls" objective.  

**Unresolved Cases:**  
- **Untested Possibility:** Could other operations (e.g., `load_dictionary` or `index_accounts`) also enable `account_expanded`?  
- **Evidence-Ruled-Out Possibility:** Aggregation (`aggregate`) or mapping (`map_lines`) were unnecessary here, as the deliverable did not require grouped totals or reporting lines.  

**Alternative Explanations:**  
- The success might depend on the absence of conflicting expansions (e.g., `expand_period` or `expand_store`) in this case.  
- If the `base_worksheet` lacked nested account groups, `expand_account` would fail, but this was not tested here.  

**Caveat:**  
This rule applies only to cases where `account_expanded` is the sole required output. Trajectory **R01** does not confirm whether `expand_account` is universally sufficient for all "materialization" tasks.

[reuse skill: apply-index-accounts-tool | when: generating account index | provides: account_index]
