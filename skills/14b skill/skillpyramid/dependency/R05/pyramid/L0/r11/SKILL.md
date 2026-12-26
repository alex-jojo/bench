---
name: dependency-r05-r11
description: |
  Provisional Skill: **Expanding Period Groups Requires Outermost Group Precondition**
---

### Provisional Skill: **Expanding Period Groups Requires Outermost Group Precondition**

**Supported Rule**:  
Attempting to expand a period group (`expand_period`) fails if it is not the outermost remaining group on the worksheet. This is inferred from the irreversible failure in step 4 of trajectory R11, where `expand_period` was called but resulted in `candidate_void` with no further operations allowed. The available outputs at that step included only `base_worksheet`, `account_index`, and `dictionary_attached`, suggesting no prior expansion had unlocked the period group.

**Applicability**:  
This rule applies when the worksheet's structure requires hierarchical expansion (e.g., store → account → period). The failure in R11 indicates that `expand_period` cannot be applied until outer groups (e.g., `expand_store` or `expand_account`) are first processed, even if the period group is explicitly required in the work order.

**Unresolved Cases**:  
- **Untested Possibility**: If `expand_store` or `expand_account` had been called before `expand_period`, the period expansion might have succeeded. This remains untested in R11, as the trajectory directly attempted `expand_period` without prior expansions.  
- **Evidence-Ruled-Out Case**: The direct application of `expand_period` without prerequisites is invalid, as confirmed by the irreversible failure in R11.  

**Alternative Explanations**:  
The failure could also stem from missing prerequisites like `source_rows` or `mapped_rows`, but these are not explicitly linked to period expansion in the tool descriptions. The skill focuses on the observed dependency between group expansion order and the irreversibility of the failure.  

**Trajectory Reference**:  
- **R11**: `expand_period` failed irreversibly after indexing and dictionary loading, indicating outermost-group dependencies.
