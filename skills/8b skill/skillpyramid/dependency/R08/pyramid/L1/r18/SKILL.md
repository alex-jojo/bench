---
name: dependency-r08-r18
description: |
  Expand Store Group to Materialize Store Key using reusable group expansion
---

### Provisional Skill: **Expand Store Group to Materialize Store Key**

**Purpose**  
Unlock the `store_expanded` key by applying the generalized group expansion capability, ensuring prerequisite outputs are available for downstream processing.

**When to Use**  
When the deliverable requires `store_expanded` and the worksheet contains `account_index` and `dictionary_attached` but lacks `store_expanded`. Use this operation to materialize the store group key before publication.

**Inputs / Expected Context**  
- Group name: `store`  
- Worksheet must contain `account_index` and `dictionary_attached`  
- No prior expansion of the `store` group by the supplier or during this order  

**Workflow**  
1. **Verify prerequisites**: Confirm `account_index` and `dictionary_attached` are available in `available_outputs`.  
2. **Invoke reusable expansion**:  
   [reuse skill: expand-group-to-materialize-key | when: group=store | provides: store_expanded]  
3. **Verify output**: Confirm `store_expanded` appears in `available_outputs`.  
4. **Proceed**: Use `store_expanded` for subsequent steps (e.g., mapping, aggregation) or publication.  

**Verification**  
Check that `store_expanded` is present in `available_outputs` and matches expected structure. If the operation fails, the candidate is voided, and the order must be re-evaluated.  

**Constraints / Guardrails**  
- **Single-use**: Reapplying expansion to `store` voids the candidate.  
- **Prerequisites**: Missing `account_index` or `dictionary_attached` prevents expansion.  
- **Irreversibility**: Failed expansions permanently void the candidate.  

**Output**  
The `store_expanded` key output, enabling downstream operations like mapping or aggregation.
