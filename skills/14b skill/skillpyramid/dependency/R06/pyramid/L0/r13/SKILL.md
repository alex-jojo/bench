---
name: dependency-r06-r13
description: |
  Provisional Skill: Prerequisite Validation for Expansion Operations
---

### Provisional Skill: Prerequisite Validation for Expansion Operations

**Observations:**  
In trajectory R13, attempting `expand_store` immediately after `expand_account` caused a permanent void (terminal `work_order_ended`: true). The available outputs at step 4 only included `account_expanded`, `base_worksheet`, and `dictionary_attached`, with missing prerequisites like `mapped_rows` and `account_index`. This suggests that `expand_store` requires unmet dependencies (e.g., mapped data or indexed accounts) to succeed.

**Supported Rules:**  
- **Prerequisite Dependency:** Expansion operations (e.g., `expand_store`) likely require prior processing steps (e.g., `map_lines` or `index_accounts`) to generate necessary intermediate outputs.  
- **Single-Use Constraint:** Applying an operation with unmet prerequisites voids the candidate, as seen when `expand_store` failed due to missing `mapped_rows` or `account_index`.

**Unresolved Cases:**  
- The exact prerequisites for `expand_store` are not explicitly documented in the tool descriptions. Alternative explanations include:  
  - **Untested Possibility:** `expand_store` might require `period_expanded` first (though this is speculative).  
  - **Evidence-Ruled-Out Possibility:** `expand_store` cannot succeed without `mapped_rows` (implied by the void after step 4).  

**Applicability:**  
This skill applies to tasks requiring `store_expanded` as a deliverable. Prioritize completing `map_lines` and `index_accounts` before attempting `expand_store`. Inspection (`inspect`) is recommended to confirm prerequisite outputs are available.  

**Cited Trajectory:**  
- R13: `expand_store` failed with `candidate_void` after `expand_account`, indicating missing dependencies.
