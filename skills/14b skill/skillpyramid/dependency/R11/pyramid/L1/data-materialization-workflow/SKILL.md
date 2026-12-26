---
name: data-materialization-workflow
description: |
  Abstract skill for unlocking structured outputs through hierarchical data expansion and processing
---

# Data Materialization Workflow  

## Purpose  
Enable structured data materialization by applying targeted expansions, indexing, mapping, and aggregation operations to produce required outputs like `account_expanded`, `store_expanded`, `period_expanded`, `account_index`, `mapped_rows`, or `store_totals`  

## When to Use  
When the deliverable requires materializing specific data keys (e.g., account, store, period groups) or derived outputs (e.g., account index, mapped rows, aggregated totals) through a sequence of expansion, indexing, and mapping operations  

## Inputs / Expected Context  
- Starting stock containing supplier batch data  
- Required output specified in the work order (e.g., `account_expanded`, `mapped_rows`)  
- Available tools: `expand_account`, `expand_store`, `expand_period`, `index_accounts`, `map_lines`, `aggregate`  

## Workflow  
1. **Inspect** the worksheet to confirm starting stock and required outputs  
2. **Expand** relevant groups (account, store, period) to unlock structural data  
3. **Index accounts** if required for mapping or aggregation  
4. **Map lines** to assign reporting lines to source accounts when needed  
5. **Aggregate** to produce totals if the deliverable requires `store_totals`  
6. **Publish** when the required output is present in `available_outputs`  

## Verification  
- Confirm the required output (e.g., `account_expanded`, `mapped_rows`) is in `available_outputs`  
- Ensure no unmet prerequisites (e.g., `account_index` for mapping, `source_rows` for aggregation)  

## Constraints / Guardrails  
- Operations must follow dependency order (e.g., `index_accounts` before `map_lines`, `expand_period` before `source_rows`)  
- Expansions and indexing must be applied only when their outputs are explicitly required  
- Avoid redundant operations (e.g., expanding groups not needed for the deliverable)  

## Output  
Materialized key output matching the work order's deliverable (e.g., `account_expanded`, `mapped_rows`, `store_totals`)
