---
name: dependency-r05-r12
description: |
  Provisional Skill: Dictionary Attachment Prerequisites
---

### Provisional Skill: Dictionary Attachment Prerequisites

**Supported Rule**:  
To attach the account dictionary (`dictionary_attached`), the `index_accounts` operation must be completed first to generate the `account_index` prerequisite. This is inferred from the failure of the `load_dictionary` action in trajectory **R12**, which voided the candidate despite being called after `expand_store`. The absence of `account_index` in the available outputs (initially missing) suggests that `index_accounts` was never executed, violating the implicit dependency chain:  
`index_accounts` → `load_dictionary` → `dictionary_attached`.

**Applicability**:  
This rule applies when the target deliverable requires `dictionary_attached` and the starting stock lacks `account_index`. The trajectory confirms that skipping `index_accounts` leads to irreversible failure when invoking `load_dictionary`.

**Unresolved Cases**:  
- Whether `load_dictionary` could succeed if `index_accounts` is run *after* `load_dictionary` (though this contradicts typical dependency logic).  
- Whether the `account_expanded` in starting_stock could substitute for `account_index` (not observed here).  

**Observations Cited**:  
- Trajectory **R12** failed at step 4 (`load_dictionary`) with `candidate_void`, despite `account_expanded` being present.  
- `account_index` was initially missing and never generated.  

**Alternative Explanation**:  
The system might allow `load_dictionary` to proceed without `account_index` if the dictionary is pre-attached in the base worksheet. However, the failure in R12 rules out this possibility for this instance.
