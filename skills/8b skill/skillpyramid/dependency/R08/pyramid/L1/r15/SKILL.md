---
name: dependency-r08-r15
description: |
  Ensures `source_rows` is available for `map_lines` through group expansion
---

### Dependency on `source_rows` for `map_lines`

**Purpose**  
Guarantees the presence of `source_rows` by expanding required groups, enabling successful execution of `map_lines`.

**When to Use**  
Before invoking `map_lines` when `source_rows` is not available in the worksheet. This ensures prerequisite data is materialized for mapping operations.

**Inputs / Expected Context**  
- A group name (e.g., `period`, `account`, `store`) to expand.  
- The worksheet must contain the supplier's batch and prerequisite outputs like `dictionary_attached`.  
- No prior expansion of the same group may have been applied by the supplier or during this order.

**Workflow**  
1. **Reuse group expansion**:  
   ```text
   [reuse skill: expand-group-to-materialize-key | when: group expansion needed | provides: expanded group key]
   ```  
   Apply this to unlock the group's key output (e.g., `period_expanded`, `account_expanded`, `store_expanded`).  
2. **Verify expansion**: Confirm the expanded output (e.g., `period_expanded`) is present in `available_outputs`.  
3. **Proceed to mapping**: Once expanded, `map_lines` can be applied, as `source_rows` is now materialized through the group expansion process.  

**Verification**  
Check that `source_rows` is available in `available_outputs` after expansion. If the operation fails, the candidate is voided, and the order must be re-evaluated.  

**Constraints / Guardrails**  
- **Single-use**: Reusing this operation on the same group voids the candidate.  
- **Prerequisites**: Ensure `dictionary_attached` and other required outputs are available before expansion.  
- **Irreversibility**: Failed expansions (e.g., due to missing prerequisites) permanently void the candidate.  

**Output**  
The expanded group key output (e.g., `period_expanded`), which satisfies the prerequisite for `map_lines` and enables downstream processing.
