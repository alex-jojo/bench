---
name: dependency-r10-r02
description: |
  Expand period group using the shared expand-group capability
---

### Period Expansion via Shared Group Operation  
**Purpose**  
Expand the period group using the shared group expansion capability to produce `period_expanded`, satisfying the deliverable requirement.  

**When to Use**  
- When the deliverable explicitly requires `period_expanded` and no other grouping expansions are needed.  
- When the period group is the outermost remaining group on the worksheet.  

**Inputs / Expected Context**  
- The worksheet must contain the necessary preconditions (e.g., `dictionary_attached` for account-related expansions).  
- The period group must be the outermost remaining group in the worksheet.  

**Workflow**  
1. [reuse skill: expand-group | when: period expansion needed | provides: direct group expansion]  
2. Verify `period_expanded` appears in `available_outputs`.  
3. Publish the worksheet once `period_expanded` meets the deliverable criteria.  

**Verification**  
- Confirm `period_expanded` is present in `available_outputs`.  
- Ensure publication succeeds after the expanded period group is available.  

**Constraints / Guardrails**  
- This operation is irreversible and voids the candidate if applied after `period_expanded` is already present.  
- Requires the period group to be the outermost remaining group.  
- Cannot be used for aggregated outputs (`store_totals`) or mapped rows (`mapped_rows`).  

**Output**  
- The `period_expanded` output directly satisfies the deliverable requirement.
