---
name: dependency-r09-r09
description: |
  Provisional Skill: Account Index Handoff Workflow
---

### Provisional Skill: Account Index Handoff Workflow

**Supported Rule**:  
When the deliverable requires an `account_index`, expanding the account group (`expand_account`) is a necessary prerequisite for indexing accounts (`index_accounts`). This sequence was successfully applied in trajectory **R09**, where `expand_account` was performed before `index_accounts`, enabling the required output.

**Applicability**:  
This rule applies when the worksheet lacks `account_expanded` and `source_rows` (as observed in R09's initial state). The `expand_account` operation unlocks these prerequisites, making `index_accounts` viable. The successful publication in R09 confirms this dependency.

**Unresolved Cases**:  
- **Untested Possibility**: Could `load_dictionary` or other operations (e.g., `expand_period`) precede `expand_account` without conflict? The evidence does not rule this out, as the trajectory did not test alternative orders.  
- **Alternative Explanations**: The success in R09 might depend on the supplier's batch already containing account data, which could bypass some dependencies. However, the trajectory explicitly required `account_expanded` to generate `account_index`.

**Caveats**:  
- A single trajectory cannot confirm this as an *always* rule. Other scenarios might require different prerequisites (e.g., if `dictionary_attached` were mandatory).  
- The rule does not address whether `expand_account` is required for other deliverables (e.g., `store_totals`).  

**Trajectory Evidence**:  
- R09: `expand_account` → `index_accounts` → `publish` succeeded.  
- Initial missing outputs included `account_expanded` and `source_rows`, which were resolved by `expand_account`.
