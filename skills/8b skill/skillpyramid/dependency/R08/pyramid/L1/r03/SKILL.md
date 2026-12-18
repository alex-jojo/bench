---
name: dependency-r08-r03
description: |
  Expands the store group to produce store_expanded output for direct publication.
---

### Expand Store Group for Direct Publication

**Purpose**  
Expand the store group to materialize the `store_expanded` output, enabling immediate publication without requiring additional expansions.

**When to Use**  
When the deliverable requires `store_expanded` as the sole expanded output and no other grouping expansions are needed. Use this operation to unlock the store group's key before publication.

**Inputs / Expected Context**  
- The worksheet contains the supplier's batch and prerequisite outputs like `dictionary_attached`.  
- No prior expansion of the store group has been applied by the supplier or during this order.  

**Workflow**  
1. **Identify the target group**: Store group (`store`).  
2. [reuse skill: expand-group-to-materialize-key | when: store group | provides: store_expanded]  
3. **Verify** `store_expanded` is available in `available_outputs`.  
4. **Publish** the worksheet, as `store_expanded` satisfies the deliverable requirement.  

**Verification**  
Confirm `store_expanded` appears in `available_outputs` and matches the expected key. If the operation fails, the candidate is voided.  

**Constraints / Guardrails**  
- **Single-use**: Reapplying this operation on the store group voids the candidate.  
- **Prerequisites**: Ensure `dictionary_attached` is available before expansion.  
- **Irreversibility**: Failed expansions (e.g., due to missing prerequisites) permanently void the candidate.  

**Output**  
The `store_expanded` output, which meets the deliverable requirement and enables publication.
