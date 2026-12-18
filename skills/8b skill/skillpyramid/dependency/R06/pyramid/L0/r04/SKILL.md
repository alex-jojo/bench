---
name: dependency-r06-r04
description: |
  Skill: Account Index Generation and Publication
---

### Skill: Account Index Generation and Publication  
**Supported Rule**: If the required output `account_index` is missing from `available_outputs`, apply the `index_accounts` tool. After generating `account_index`, inspect to confirm its presence, then publish the worksheet.  
**Applicability**: Valid when the deliverable explicitly requires `account_index` and `dictionary_attached` is already present.  
**Unresolved Cases**:  
- **Untested Possibility**: If multiple grouping expansions (e.g., `expand_store`) are needed alongside `index_accounts`, this rule does not address those dependencies.  
- **Evidence Rules Out**: Expanding `account`, `period`, or `store` groups is unnecessary in this case, as the trajectory succeeds without them.  
**Observations**:  
- Trajectory `R04` confirms that `index_accounts` directly produces `account_index` (step 2), which satisfies the deliverable.  
- Publication succeeds (step 4) only after `account_index` is available, validating the dependency chain.  
- The episode uses 4 calls (inspect, index_accounts, inspect, publish), exceeding the minimum of 2 calls, indicating suboptimal efficiency but correct logic.  

This rule prioritizes direct generation of the required output and avoids unnecessary steps, preserving alternative explanations for more complex scenarios.
