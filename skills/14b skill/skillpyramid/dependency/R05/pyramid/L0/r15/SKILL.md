---
name: dependency-r05-r15
description: |
  Provisional Skill: Prerequisite Validation for Mapping
---

### Provisional Skill: Prerequisite Validation for Mapping  
**Rule:** The `map_lines` tool requires `source_rows` as a prerequisite. Attempting to apply `map_lines` without `source_rows` voids the candidate and ends the order.  

**Applicability:**  
- Observed in trajectory **R15** (step 4): The agent applied `map_lines` without `source_rows` in the available outputs, triggering a void.  
- The `source_rows` were listed as "initially_missing_outputs" in the work order setup.  

**Untested Possibility vs. Evidence-Ruled-Out Cases:**  
- **Ruled Out:** Direct application of `map_lines` without `source_rows` is invalid (confirmed by R15's failure).  
- **Untested:** Whether `expand_store` (which produces `store_expanded`) or another expansion tool could generate `source_rows` as an intermediate step. The trajectory did not attempt this.  

**Alternative Explanations Preserved:**  
- The absence of `source_rows` might stem from unperformed expansions (e.g., `expand_store` not called). Future tasks should verify if expansions are required to unlock `source_rows` before mapping.  

**Key Takeaway:** Always inspect available outputs for `source_rows` before invoking `map_lines`. If missing, consider prerequisite expansions.
