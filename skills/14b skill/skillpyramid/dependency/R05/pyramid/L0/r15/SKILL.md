---
name: dependency-r05-r15
description: |
  Provisional Skill: Prerequisite Validation for Mapping Operations
---

### Provisional Skill: Prerequisite Validation for Mapping Operations

**Supported Rule**:  
The `map_lines` tool requires the presence of `source_rows` in available outputs to execute successfully. Attempting `map_lines` without this prerequisite voids the candidate and ends the order.  

**Applicability**:  
Observed in trajectory **R15** (step 4): The agent attempted `map_lines` when `source_rows` was explicitly listed as a missing output in the initial state. This triggered an irreversible failure (`candidate_void`), confirming that `source_rows` is a mandatory prerequisite for `map_lines`.  

**Untested Possibility**:  
Whether `expand_store` (which produces `store_expanded`) could implicitly generate or expose `source_rows` as part of its output. This remains unverified, as the trajectory did not attempt `expand_store` before `map_lines`.  

**Unresolved Case**:  
The trajectory does not confirm if other expansions (e.g., `expand_account`, `expand_period`) could also generate `source_rows` or if `source_rows` is strictly dependent on `expand_store`. Alternative explanations for `source_rows` availability are preserved.  

**Observation Context**:  
- Initial missing outputs included `source_rows` (trajectory R15, initial state).  
- `map_lines` failure in step 4 directly correlates with the absence of `source_rows`.  
- No alternative steps (e.g., `expand_store`) were executed to resolve this dependency.  

**Conclusion**:  
Always verify the presence of `source_rows` before invoking `map_lines`. If absent, prioritize expansions that might expose it (e.g., `expand_store`), though this remains untested in this case.
