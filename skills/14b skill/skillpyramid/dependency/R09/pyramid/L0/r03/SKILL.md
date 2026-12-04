---
name: dependency-r09-r03
description: |
  Provisional Skill: Account Expansion Dependency
---

### Provisional Skill: Account Expansion Dependency

**Supported Rule**:  
To materialize `account_expanded` for an account handoff task, **expand outermost groups** (e.g., `store` and `period`) before expanding the account group. This sequence ensures prerequisites are met for the account expansion operation.

**Applicability**:  
- Observed in trajectory **R03**: Expanding `store` (step 1) → `period` (step 2) → `account` (step 3) successfully generated `account_expanded`, meeting the deliverable.  
- The `expand_account` operation required prior expansion of outer groups, as indicated by the incremental availability of outputs (`store_expanded`, `period_expanded`, then `account_expanded`).  

**Unresolved Cases**:  
- **Untested Possibility**: If the account group is not nested within store/period, direct `expand_account` might suffice (no evidence here).  
- **Evidence-Ruled-Out Case**: Expanding `account` alone without prior expansion of outer groups would fail (trajectory R03’s success depends on this sequence).  

**Alternative Explanations**:  
- The order of expansions (store → period → account) might be specific to the worksheet’s structure. Other configurations (e.g., period first) could work but were not tested.  
- The `account_expanded` output might have been achievable via a different path (e.g., `index_accounts` or `map_lines`) if the worksheet’s dependencies differed.  

**Preserved for Future Tasks**:  
- Always inspect available outputs and dependencies before expanding nested groups.  
- Prioritize expanding outermost groups when the required output depends on nested structures.
