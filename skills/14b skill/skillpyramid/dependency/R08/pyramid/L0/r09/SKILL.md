---
name: dependency-r08-r09
description: |
  Provisional Skill: Store Expansion Precedes Account Indexing
---

### Provisional Skill: Store Expansion Precedes Account Indexing

**Supported Rule**:  
To generate the `account_index` output, the `expand_store` operation must be executed first to unlock `source_rows` data. This is evidenced by trajectory **R09**, where `expand_store` (Step 2) was called before `index_accounts` (Step 3), enabling the required output `account_index` to be produced. The observation confirms that `source_rows` became available only after `expand_store` completed.

**Applicability**:  
This rule applies when the `account_index` is a required output and `source_rows` are not already present in the worksheet. The trajectory shows that `expand_store` is a prerequisite for `index_accounts` in this context.

**Unresolved Cases**:  
- **Untested Possibility**: Whether `expand_account` or `expand_period` might also unlock prerequisites for `index_accounts` in other configurations (not tested in this trajectory).  
- **Evidence-Ruled-Out Case**: The need to call `expand_store` *after* `index_accounts` is ruled out here, as attempting `index_accounts` without `source_rows` would void the candidate (per public instructions).  

**Alternative Explanations**:  
Other trajectories might require different expansion orders or additional steps (e.g., `load_dictionary` or `map_lines`) depending on the deliverable. This instance does not confirm universal dependencies beyond the store expansion → account indexing sequence.
