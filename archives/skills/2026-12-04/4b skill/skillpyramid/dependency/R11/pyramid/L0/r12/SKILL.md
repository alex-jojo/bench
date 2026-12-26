---
name: dependency-r11-r12
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Applying the `index_accounts` tool after the supplier's batch has been processed voids the candidate.**  

**Observations Establish:**  
- The `index_accounts` operation was applied in step 4, but it caused a **candidate void** (terminal state: `candidate_voided`: true).  
- The supplier's batch was already present in the worksheet (`starting_stock` included `base_worksheet` and `account_expanded`).  
- The task required delivering the `account_index`, but the operation failed, indicating a conflict between the supplier's batch and the tool's application.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Ruled-Out:** The `index_accounts` tool cannot be applied if the supplier's batch has already provided the necessary data (e.g., `account_expanded`). This is confirmed by the voided candidate, as reapplying the tool after the supplier's batch is invalid.  
- **Untested:** Whether the `index_accounts` tool could be applied without the supplier's batch (e.g., using only `account_expanded` and `source_rows`) remains unexplored. The task explicitly requires using the supplier's batch, so this scenario is not applicable here.  

**Alternative Explanations:**  
- The failure might stem from missing prerequisites (e.g., `source_rows` or `store_expanded`), but the terminal state attributes the void to the `index_accounts` operation itself, not missing inputs.  
- The tool's single-use rule (voiding the candidate if applied after supplier processing) is the primary evidence, not an unmet dependency.  

**Applicability:**  
- This rule applies to workflows where the supplier's batch is already present and the `index_accounts` tool is used to generate the `account_index`. Reapplication of `index_accounts` after the supplier's batch is invalid.  

**Trajectory ID:** R12  
**Key Step:** Step 4 (`index_accounts`) caused a candidate void, confirming the rule.
