---
name: dependency-r08-r13
description: |
  Ensures store expansion prerequisites are met before applying group expansion to materialize keys
---

### Provisional Skill: Store Expansion Prerequisites  
**Purpose**  
Validate and prepare the worksheet for store group expansion by ensuring prerequisite outputs are available and no conflicting expansions have been applied.  

**When to Use**  
Before attempting to expand the store group (`expand_store`), to verify that required dependencies (e.g., `account_index`, `dictionary_attached`) are present and that no prior expansion of the same group has invalidated the candidate.  

**Inputs / Expected Context**  
- The worksheet must contain the supplier's batch and prerequisite outputs like `account_index` or `dictionary_attached`.  
- No prior expansion of the `store` group may have been applied by the supplier or during this order.  

**Workflow**  
1. **Check for existing expansions**: Confirm no prior `expand_store` operation has been applied (supplier or order).  
2. **Verify prerequisites**: Ensure `account_index` and `dictionary_attached` are available in `available_outputs`.  
3. **Delegate expansion**: Use [reuse skill: expand-group-to-materialize-key | when: expand_store | provides: store expansion] to materialize the `store_expanded` key.  
4. **Validate output**: Confirm `store_expanded` appears in `available_outputs` after expansion.  

**Verification**  
- The `store_expanded` output must be present in `available_outputs` after expansion.  
- No `candidate_void` errors should occur during the expansion process.  

**Constraints / Guardrails**  
- **Single-use**: Reapplying `expand_store` after this skill voids the candidate.  
- **Prerequisites**: Missing `account_index` or `dictionary_attached` causes failure.  
- **Irreversibility**: Failed expansions permanently void the candidate.  

**Output**  
The `store_expanded` key output, enabling downstream operations like mapping or aggregation.
