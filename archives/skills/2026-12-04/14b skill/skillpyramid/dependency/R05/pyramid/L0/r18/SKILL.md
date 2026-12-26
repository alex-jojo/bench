---
name: dependency-r05-r18
description: |
  Provisional Skill: Expand Store Group for Store Key Materialization
---

### Provisional Skill: Expand Store Group for Store Key Materialization

**Supported Rule**:  
To fulfill a work order requiring `store_expanded`, the `expand_store` tool must be applied to open the exposed store group. This directly generates the required output `store_expanded` and satisfies the deliverable.

**Applicability**:  
- **Ruled Out**: Expanding account (`expand_account`) or period (`expand_period`) groups alone does not produce `store_expanded` (as seen in trajectory R18, where these steps failed to meet the deliverable).  
- **Untested Alternative**: Whether `expand_store` could have succeeded if applied directly, bypassing unrelated expansions (e.g., account/period). The evidence does not rule this out, as R18 did not attempt it.  

**Unresolved Cases**:  
- Whether `expand_store` requires prerequisites (e.g., `dictionary_attached` or `account_index`) not explicitly tested in this trajectory.  
- Whether partial expansions (e.g., `expand_account` + `expand_store`) could coexist without conflict.  

**Citation**:  
Trajectory R18 demonstrates that `expand_account` and `expand_period` do not fulfill the `store_expanded` requirement, but the necessity of `expand_store` remains untested.
