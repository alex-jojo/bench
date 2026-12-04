---
name: dependency-r08-r05
description: |
  Provisional Skill: **Map Lines After Dictionary Load and Store Expansion**
---

### Provisional Skill: **Map Lines After Dictionary Load and Store Expansion**

**Supported Rules**  
- **Prerequisite Sequence**: To produce `mapped_rows`, first ensure `dictionary_attached` via [reuse skill: dictionary-attachment-prerequisite | when: dictionary_attached missing | provides: dictionary_attached], then expand the store group (`expand_store`) to expose `source_rows`.  
- **Output Dependency**: `map_lines` requires `source_rows` (from `expand_store`) and the dictionary (`dictionary_attached` from reuse).  
- **Publication Trigger**: Once `mapped_rows` is available, `publish` completes the task.  

**Applicability**  
- This sequence applies when the starting stock includes `account_expanded`, `period_expanded`, and `account_index` (as in this case).  
- `expand_store` is critical to unlock `source_rows`, which is a direct prerequisite for `map_lines`.  

**Unresolved Cases**  
- **Untested Possibility**: Could `expand_account` or `expand_period` ever be required if starting stock lacks `account_expanded`/`period_expanded`? (Not ruled out here.)  
- **Alternative Explanation**: If `source_rows` were already present in starting_stock, `expand_store` might be skipped.  

**Evidence from Trajectory R05**  
- Reuse of `dictionary-attachment-prerequisite` (step 1) and `expand_store` (step 2) enabled `map_lines` (step 3) to generate `mapped_rows`.  
- The evidence rules out needing `aggregate` or `index_accounts` here, as the task did not require `store_totals` or a new account index.  

**Note**: A single trajectory cannot confirm this sequence as universally optimal, but it aligns with the observed dependencies in this case.
