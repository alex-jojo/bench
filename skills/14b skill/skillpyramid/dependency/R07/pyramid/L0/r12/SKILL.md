---
name: dependency-r07-r12
description: |
  Provisional Skill: Account Index Prerequisite
---

### Provisional Skill: Account Index Prerequisite

**Supported Rule**:  
To generate the `account_index` via `index_accounts`, the `dictionary_attached` output must first be present on the worksheet. This is inferred from the failure in trajectory **R12**, where calling `index_accounts` without attaching the dictionary caused irreversible voiding of the candidate.

**Applicability**:  
This rule applies when the work order requires `account_index` as a deliverable. The evidence from R12 confirms that missing `dictionary_attached` (not listed in starting_stock or generated via `load_dictionary`) invalidates `index_accounts`.

**Unresolved Cases**:  
- Whether other prerequisites (e.g., `mapped_rows`, `account_expanded`) are also required for `index_accounts` remains untested in this case.  
- The trajectory does not confirm if `load_dictionary` could have been used to satisfy the missing `dictionary_attached` before `index_accounts`.

**Observations**:  
- In R12, `index_accounts` failed with `candidate_void` after expanding `account` and `store` groups but without attaching the dictionary.  
- The starting_stock and steps omitted `load_dictionary`, leaving `dictionary_attached` unproduced.  

**Alternative Explanations**:  
While the dictionary is ruled out as a prerequisite here, other dependencies (e.g., `source_rows` or `period_expanded`) might also be necessary for `index_accounts` but were not tested in this trajectory.
