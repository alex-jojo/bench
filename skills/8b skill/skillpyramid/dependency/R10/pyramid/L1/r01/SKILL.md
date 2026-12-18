---
name: dependency-r10-r01
description: |
  Store Expansion with Reusable Group Expansion Capability
---

### Provisional Skill: Store Expansion with Reusable Group Expansion Capability  
**Purpose**  
Expand the store grouping using a reusable atomic operation for group expansion and finalize with publication.  

**When to Use**  
When the deliverable requires `store_expanded` directly from a preloaded `base_worksheet` without intermediate processing.  

**Inputs / Expected Context**  
- A preloaded `base_worksheet` from `starting_stock`  
- No prerequisites like `mapped_rows` or `account_index` required  

**Workflow**  
1. **Invoke Shared Expansion**:  
   [reuse skill: expand-group-and-publish | when: store expansion required | provides: store_expanded output]  
   - This delegates to the atomic group expansion and publication process  
   - The shared skill handles selecting `expand_store` and executing `publish`  

**Verification**  
Confirm `store_expanded` appears in `available_outputs` before publication. The shared skill ensures proper validation and finalization.  

**Constraints / Guardrails**  
- **Single Expansion Only**: This workflow is strictly for store grouping. Other group types require separate skills.  
- **No Reusability**: Cannot be applied to workflows requiring intermediate outputs like `mapped_rows` or `store_totals`.  
- **Irreversible**: Publication ends the order; no further processing is allowed after this step.  

**Output**  
The `store_expanded` output and a finalized worksheet ready for submission.
