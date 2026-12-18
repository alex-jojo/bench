---
name: expand-group-to-materialize-key
description: |
  Expands a specified group to unlock its corresponding key output, enabling downstream operations like mapping or aggregation.
---

### Expand Group to Materialize Key

**Purpose**  
Unlock a group's key output (e.g., `period_expanded`, `account_expanded`, `store_expanded`) by applying the appropriate expansion tool. This operation is foundational for downstream steps requiring structured group data.

**When to Use**  
When the deliverable requires materializing a group key (e.g., `period_expanded`, `account_expanded`, `store_expanded`) and no other grouping expansions are needed. Use this operation to unlock the group's key before proceeding to mapping, aggregation, or publication.

**Inputs / Expected Context**  
- A group name (e.g., `period`, `account`, `store`).  
- The worksheet must contain the supplier's batch and any prerequisite outputs (e.g., `account_index`, `dictionary_attached`).  
- No prior expansion of the same group may have been applied by the supplier or during this order.

**Workflow**  
1. **Identify the target group** (e.g., `period`, `account`, `store`).  
2. **Apply the corresponding expansion tool** (`expand_period`, `expand_account`, or `expand_store`) to materialize the group's key output.  
3. **Verify** the expanded output (e.g., `period_expanded`, `account_expanded`, `store_expanded`) is available in `available_outputs`.  
4. **Proceed** to subsequent steps (e.g., mapping, aggregation, or publication) as required by the deliverable.  

**Verification**  
Confirm the expanded output (e.g., `period_expanded`) is present in `available_outputs` and matches the expected key. If the operation fails, the candidate is voided, and the order must be re-evaluated.  

**Constraints / Guardrails**  
- **Single-use**: Applying this operation again on the same group voids the candidate.  
- **Prerequisites**: Ensure prerequisite outputs (e.g., `account_index`, `dictionary_attached`) are available before expansion.  
- **Irreversibility**: Failed expansions (e.g., due to missing prerequisites) permanently void the candidate.  

**Output**  
The expanded group key output (e.g., `period_expanded`, `account_expanded`, `store_expanded`), which satisfies the deliverable requirement and enables downstream processing.
