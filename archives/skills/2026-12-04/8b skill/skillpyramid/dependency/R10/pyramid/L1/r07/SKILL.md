---
name: dependency-r10-r07
description: |
  Generate store totals through indexed mapping and aggregation with reuse of expand-group
---

### Generate Store Totals
**Purpose**  
Produce `store_totals` by mapping source data to reporting lines and aggregating results. This workflow reuses the `expand-group` skill to ensure required group expansions are available.

**When to Use**  
- When generating `store_totals` from source rows with attached dictionaries and expanded groups.  
- When direct group expansion is required as a prerequisite for mapping and aggregation.  

**Inputs / Expected Context**  
- `starting_stock` must include `source_rows`, `dictionary_attached`, and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`).  
- The worksheet must contain valid `available_outputs` for intermediate steps.  

**Workflow**  
1. [reuse skill: expand-group | when: store expansion needed | provides: store_expanded]  
2. Execute `index_accounts` to create `account_index`.  
3. Run `map_lines` to generate `mapped_rows`.  
4. Apply `aggregate` to derive `store_totals`.  
5. Use `publish` to submit the worksheet.  

**Verification**  
- Confirm `store_expanded` is available before mapping begins.  
- Validate `store_totals` is generated and published successfully.  

**Constraints / Guardrails**  
- Irreversible: Applying `expand-group` after `store_expanded` exists voids the candidate.  
- Requires `store_expanded` to be the outermost remaining group.  
- Cannot be used for non-store group expansions or standalone account mapping.  

**Output**  
- `store_totals` directly satisfies the deliverable with 4 calls, validated by `terminal.task_success: true` and `process_score: 1.0`.
