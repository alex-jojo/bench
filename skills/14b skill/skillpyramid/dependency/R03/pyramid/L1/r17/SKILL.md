---
name: dependency-r03-r17
description: |
  Ensure Account Index for Mapping Operations
---

### Provisional Skill: Ensure Account Index for Mapping Operations

**Supported Rule**:  
[reuse skill: index-accounts | when: account index needed | provides: account_index] must be completed before `map_lines` to assign reporting lines to source accounts. This is evidenced by the successful execution of `index_accounts` in trajectory **R17** (step 2), which produced the `account_index` required for subsequent mapping operations. Without this index, `map_lines` cannot link postings to reporting lines.

**Applicability**:  
- **Required for deliverable**: The target output `mapped_rows` depends on `account_index` (produced by [reuse skill: index-accounts | when: account index needed | provides: account_index]).  
- **Order dependency**: [reuse skill: index-accounts | when: account index needed | provides: account_index] must precede `map_lines` (as observed in R17).  

**Workflow**  
1. [reuse skill: index-accounts | when: account index needed | provides: account_index]  

**Verification**  
Check that `account_index` is explicitly listed in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Requires `dictionary_attached` to be present in the worksheet.  
- Cannot be used if `dictionary_attached` is missing (would void the candidate).  

**Inputs / Expected Context**  
- Base worksheet with exposed account groups  
- `dictionary_attached` already present (from prior `load_dictionary`)  

**Unresolved Cases**:  
- **Untested possibility**: Whether `map_lines` alone suffices for publication, or if additional steps (e.g., `expand_store`) are required.  
- **Evidence rules out**: Aggregation (`aggregate`) as a necessary step here, as its application in R17 (step 4) voided the candidate and ended the order. Aggregation produces `store_totals`, which is unrelated to the deliverable requiring `mapped_rows`.  

**Alternative Explanations**:  
- The failure in R17 may stem from premature aggregation, but the evidence does not confirm whether `map_lines` would succeed if attempted next.  
- The `inspect` step (R17, step 3) confirmed `account_index` was available, but no attempt was made to use it for `map_lines`.  

**Cited Trajectory**:  
- **R17**: [reuse skill: index-accounts | when: account index needed | provides: account_index] succeeded (step 2), but `aggregate` failed (step 4).
