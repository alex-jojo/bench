---
name: dependency-r03-r08
description: |
  Expand store, account, and period groups using the expand-group skill to unlock source_rows for publication.
---

### Expand Groups for Publication  
**Purpose**  
Expand store, account, and period groups sequentially using the `expand-group` skill to make `source_rows` available for publication.  

**When to Use**  
Use this skill when the deliverable requires `source_rows` and the starting stock includes `base_worksheet`, `account_index`, and `dictionary_attached`. It assumes explicit exposure of grouping keys (store, account, period) via expansions.  

**Inputs / Expected Context**  
- `base_worksheet` with preloaded `account_index` and `dictionary_attached`.  
- No prior expansions of `store_expanded`, `account_expanded`, or `period_expanded`.  

**Workflow**  
1. [reuse skill: expand-group | when: expand store | provides: store_expanded]  
2. [reuse skill: expand-group | when: expand account | provides: account_expanded]  
3. [reuse skill: expand-group | when: expand period | provides: period_expanded]  
4. Verify `store_expanded`, `account_expanded`, and `period_expanded` are in `available_outputs`.  
5. Publish `source_rows` once all expansions are complete.  

**Verification**  
Confirm `source_rows` appears in `available_outputs` after all three expansions and no intermediate steps (e.g., `map_lines`, `aggregate`) are required.  

**Constraints / Guardrails**  
- Relies on `expand-group` for atomic group expansion; cannot handle non-sequential or combined expansions.  
- Requires `dictionary_attached` for account expansion; missing preconditions invalidate the workflow.  

**Output**  
`source_rows` becomes available for publication after sequential group expansions.
