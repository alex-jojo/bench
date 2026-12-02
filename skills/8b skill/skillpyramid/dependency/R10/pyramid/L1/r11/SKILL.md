---
name: dependency-r10-r11
description: |
  Ensure prerequisites for period expansion using shared group expansion capability
---

### Period Expansion Prerequisites  
**Purpose**  
Verify required preconditions for period expansion by leveraging the shared group expansion capability.  

**When to Use**  
- When the deliverable requires `period_expanded` and the worksheet lacks preconditions for grouping expansion.  

**Inputs / Expected Context**  
- The worksheet must contain `load_dictionary` and `index_accounts` to establish data linkage.  
- The target output must be `period_expanded`.  

**Workflow**  
1. Confirm `load_dictionary` and `index_accounts` are completed.  
2. [reuse skill: expand-group | when: period_expanded | provides: expand_period]  
3. Validate `period_expanded` appears in `available_outputs`.  
4. Publish the worksheet once prerequisites and expansion are satisfied.  

**Verification**  
- Confirm `period_expanded` is present in `available_outputs`.  
- Ensure publication succeeds after expansion.  

**Constraints / Guardrails**  
- Requires period group to be the outermost remaining group.  
- Cannot be used for aggregated outputs (`store_totals`) or mapped rows (`mapped_rows`).  
- Irreversible: Applying after `period_expanded` exists voids the candidate.
