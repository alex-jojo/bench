---
name: dependency-r12-r11
description: |
  Provisional Skill: **Expand Store Requires Precondition Compliance**
---

### Provisional Skill: **Expand Store Requires Precondition Compliance**

**Supported Rules:**  
1. **Expand Store Dependency:** The `expand_store` operation must be applied **only after** prerequisite outputs (e.g., `dictionary_attached`, `account_index`) are available. Failure to meet these prerequisites voids the candidate.  
2. **Single-Use Constraint:** Attempting `expand_store` after it has been previously applied (by the supplier or during this order) or when prerequisites are missing results in an irreversible failure.  

**Applicability:**  
- Valid for workflows requiring `store_expanded` as a deliverable.  
- Applicable when `expand_store` is listed in the tool order but fails due to missing prerequisites or prior execution.  

**Unresolved Cases:**  
- **Untested Possibility:** The failure could stem from an unlisted prerequisite (e.g., a nested group expansion).  
- **Ruled Out:** The failure is not due to a missing tool (e.g., `expand_store` is explicitly in the tool list).  

**Observations:**  
- Trajectory `R11` failed at `expand_store` (Step 4), voiding the candidate.  
- Prior steps successfully completed `index_accounts` and `load_dictionary`, suggesting prerequisites were met.  
- The terminal outcome confirms the failure was irreversible, aligning with the "single-use" constraint.  

**Alternative Explanations:**  
- The `expand_store` operation might require an unmentioned prerequisite (e.g., a specific grouping state).  
- The supplier may have already applied `expand_store`, rendering it unusable in this context.  

**Note:** This skill does not establish an "always" rule. Success depends on unobserved conditions or tool-specific constraints.
