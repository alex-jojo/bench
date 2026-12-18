---
name: dependency-r08-r01
description: |
  Expands the period group to materialize the period_expanded key output using a shared group expansion capability
---

### Provisional Skill: Period Expansion for Target Output  
**Purpose**  
Leverage the shared group expansion capability to materialize the `period_expanded` key output when specifically required, without unnecessary expansions.  

**When to Use**  
When the deliverable explicitly requires `period_expanded` and no other grouping expansions (e.g., `store_expanded`, `account_expanded`) are needed. Use this operation to unlock the period group's key before proceeding to mapping, aggregation, or publication.  

**Inputs / Expected Context**  
- The group name `period` as the target for expansion.  
- The worksheet must contain the supplier's batch and prerequisite outputs like `dictionary_attached`.  
- No prior expansion of the `period` group may have been applied by the supplier or during this order.  

**Workflow**  
1. **Trigger the shared group expansion**  
   [reuse skill: expand-group-to-materialize-key | when: group is period | provides: period_expanded]  
2. **Verify** the `period_expanded` output is available in `available_outputs`.  
3. **Proceed** to subsequent steps (e.g., mapping, aggregation, or publication) as required by the deliverable.  

**Verification**  
Confirm the `period_expanded` output is present in `available_outputs` and matches the expected key. If the operation fails, the candidate is voided, and the order must be re-evaluated.  

**Constraints / Guardrails**  
- **Single-use**: Applying this operation again on the `period` group voids the candidate.  
- **Prerequisites**: Ensure `dictionary_attached` is available before expansion.  
- **Irreversibility**: Failed expansions (e.g., due to missing prerequisites) permanently void the candidate.  

**Output**  
The `period_expanded` key output, which satisfies the deliverable requirement and enables downstream processing.
