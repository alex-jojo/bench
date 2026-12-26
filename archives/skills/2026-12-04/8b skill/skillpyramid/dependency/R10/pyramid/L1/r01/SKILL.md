---
name: dependency-r10-r01
description: |
  Direct Store Expansion for Target Output using reusable group expansion
---

### Provisional Skill: Direct Store Expansion for Target Output  
**Purpose**  
Provisionally expand the store group to produce `store_expanded` when the deliverable explicitly requires this output, leveraging the reusable group expansion capability.

**When to Use**  
- When the target explicitly requires `store_expanded` and no additional grouping or mapping operations are needed.  
- When the worksheet contains the necessary preconditions (e.g., `dictionary_attached` for account expansion).  

**Inputs / Expected Context**  
- The worksheet must contain the necessary preconditions (e.g., `dictionary_attached` for account expansion).  
- The target output must be `store_expanded`.  

**Workflow**  
1. [reuse skill: expand-group | when: store expansion needed | provides: store_expanded]  
2. Verify `store_expanded` is available in `available_outputs`.  
3. Publish the worksheet once the expanded store meets the deliverable criteria.  

**Verification**  
- Confirm `store_expanded` is present in `available_outputs`.  
- Ensure publication succeeds after the expanded store is available.  

**Constraints / Guardrails**  
- This operation is irreversible and voids the candidate if applied after the required output is already present.  
- Requires the store group to be the outermost remaining group in the worksheet.  
- Cannot be used for aggregated outputs (`store_totals`) or mapped rows (`mapped_rows`).  

**Output**  
- The `store_expanded` output directly satisfies the deliverable.
