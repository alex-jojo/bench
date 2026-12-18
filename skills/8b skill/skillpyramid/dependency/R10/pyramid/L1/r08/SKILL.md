---
name: dependency-r10-r08
description: |
  Provisional Skill: Group Expansion Prerequisites for Source Rows
---

### Provisional Skill: Group Expansion Prerequisites for Source Rows

**Purpose**  
Unlock the `source_rows` deliverable by sequentially expanding required groupings using a reusable atomic operation.

**When to Use**  
When the work order requires `source_rows` as the deliverable and the starting_stock does not include it. This skill ensures all necessary group expansions are performed before final publication.

**Inputs / Expected Context**  
- A preloaded `base_worksheet` from `starting_stock`  
- No prerequisites like `mapped_rows` or `account_index` required for this trajectory  

**Workflow**  
1. **Expand Grouping Layers**:  
   - [reuse skill: expand-group-and-publish | when: expand_store | provides: store_expanded]  
   - [reuse skill: expand-group-and-publish | when: expand_period | provides: period_expanded]  
   - [reuse skill: expand-group-and-publish | when: expand_account | provides: account_expanded]  
2. **Finalize Deliverable**:  
   - Use `publish` to submit the worksheet once all expansions are complete and `source_rows` is available in `available_outputs`.  

**Verification**  
Confirm `store_expanded`, `period_expanded`, and `account_expanded` are in `available_outputs` before publishing. Publication succeeds only if the expanded outputs are valid and the deliverable is fully unlocked.

**Constraints / Guardrails**  
- **Single-Step Reuse**: This skill strictly delegates to the atomic `expand-group-and-publish` operation for each grouping.  
- **No Intermediate Steps**: Cannot be applied to workflows requiring `map_lines` or `aggregate` prior to expansion.  
- **Irreversible**: Publication ends the order; no further processing is allowed after this step.  

**Output**  
The `source_rows` deliverable, finalized via sequential group expansions and publication.
