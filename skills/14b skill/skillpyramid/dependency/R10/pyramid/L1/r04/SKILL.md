---
name: dependency-r10-r04
description: |
  Provisional Skill: **Direct Index Publication with Prerequisite Validation**
---

### Provisional Skill: **Direct Index Publication with Prerequisite Validation**

**Supported Rule**:  
If the required output (`account_index`) is generated via `index_accounts` after validating prerequisites, **publish immediately** after confirming its availability. No expansions or mappings are needed for this task.  

**Applicability**:  
- **Trajectory R04** demonstrates that `index_accounts` alone suffices to produce `account_index`, which meets the deliverable.  
- Prerequisite validation ensures `source_rows` and `dictionary_attached` (if required) are present before execution.  

**Unresolved Cases**:  
- Whether `dictionary_attached` (a starting_stock item) is strictly required for `index_accounts` remains untested.  
- No evidence rules out the need for `load_dictionary` if `dictionary_attached` were missing.  

**Key Observations**:  
- `expand_account`, `map_lines`, and aggregation tools are irrelevant here (evidenced by their absence in `available_outputs` post-`index_accounts`).  
- The episode’s failure to meet call efficiency (4 calls vs. minimum 2) suggests redundant inspections may be avoidable.  

**Alternative Explanations**:  
- The second `inspect` call in R04 might have been unnecessary if `index_accounts`’s output were guaranteed to be valid.  

**Workflow**:  
1. [reuse skill: inspect-and-validate-prerequisites | when: before executing index_accounts | provides: prerequisite validation for worksheet state and dependencies]  
2. Execute `index_accounts` to generate `account_index` if validation confirms prerequisites are satisfied.  
3. Confirm `account_index` availability via inspection.  
4. Publish the worksheet immediately if `account_index` is valid and meets deliverable requirements.  

**Verification**:  
- Confirm prerequisite validation was performed before executing `index_accounts`.  
- Ensure `account_index` is available and published without unnecessary operations.
