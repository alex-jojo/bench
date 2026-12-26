---
name: dependency-r10-r03
description: |
  Provisional Skill: Account Expansion for Handoff
---

### Provisional Skill: Account Expansion for Handoff

**Supported Rule**:  
When the required output is `account_expanded` (as in the "Account handoff" task), expanding the account group via `expand_account` is sufficient to materialize source account codes on the worksheet. This action directly produces the required output, enabling successful publication. [reuse skill: index-accounts-for-account-index | when: account index needed | provides: account_index mapping]

**Applicability**:  
This rule applies when the target is to expose account-level data (e.g., materializing source account codes) and the required output explicitly names `account_expanded`. The trajectory confirms that no prior steps (e.g., `load_dictionary`, `map_lines`) were needed for this specific task, as the `expand_account` action alone fulfilled the deliverable.

**Unresolved Cases**:  
- **Untested Possibility**: If the worksheet required additional transformations (e.g., mapping or indexing) before account expansion, this rule might not apply.  
- **Evidence-Ruled-Out Case**: The need for `index_accounts` or `map_lines` was not triggered here, as the task did not require linking accounts to external keys or assigning reporting lines.  

**Observations from Trajectory R03**:  
- After `expand_account` (step 3), `account_expanded` appeared in `available_outputs`, satisfying the task's required output.  
- Publication succeeded immediately afterward (step 4), confirming that the deliverable was met.  

**Alternative Explanations**:  
Other expansions (e.g., `expand_store`, `expand_period`) might be prerequisites in different contexts, but this instance shows they are not strictly required for `account_expanded` alone.
