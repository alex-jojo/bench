---
name: dependency-r09-r13
description: |
  Provisional Skill: Prerequisite Validation for Expansion Operations
---

### Provisional Skill: Prerequisite Validation for Expansion Operations

**Supported Rule**:  
To successfully execute `expand_account`, the prerequisite `source_rows` must be available on the worksheet. This is inferred from the failure of step 4 in trajectory R13, where `expand_account` caused a voided candidate. The absence of `source_rows` in the initial `available_outputs` (observed in step 1) and the lack of prior `map_lines` execution (which produces `mapped_rows` replacing `source_rows`) suggests this dependency.

**Applicability**:  
- **Required for `expand_account`**: Ensure `source_rows` exists via `map_lines` before invoking `expand_account`.  
- **Irrelevant expansions**: Expanding other groups (e.g., `expand_store`) does not fulfill prerequisites for `expand_account` (observed in R13: `expand_store` succeeded but `expand_account` failed).

**Unresolved Cases**:  
- **Alternative pathway**: Could `load_dictionary` or `index_accounts` indirectly enable `expand_account`? Unconfirmed; no evidence in R13 links these tools to `source_rows` availability.  
- **Order independence**: Might `expand_account` succeed if `source_rows` is generated later? Unruled out by evidence but contradicted by R13’s failure after `expand_store`.

**Observations Cited**:  
- R13 step 1: `available_outputs` lacked `source_rows`.  
- R13 step 4: `expand_account` voided the candidate, indicating a missing prerequisite.  

**Conclusion**:  
Prioritize `map_lines` to generate `mapped_rows` (replacing `source_rows`) before attempting `expand_account`. Avoid assuming expansions of unrelated groups (e.g., `expand_store`) fulfill prerequisites.
