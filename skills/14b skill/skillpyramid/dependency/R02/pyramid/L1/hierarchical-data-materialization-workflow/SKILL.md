---
name: hierarchical-data-materialization-workflow
description: |
  High-level pattern for unlocking nested data layers through sequential expansion, indexing, mapping, and aggregation
---

# Hierarchical Data Materialization Workflow  

## Purpose  
Define the reusable sequence of operations to materialize hierarchical data structures (period, store, account) and transform them into reporting-ready outputs like `mapped_rows` or `store_totals`.  

## When to Use  
When fulfilling deliverables that require nested group expansions, account indexing, line mapping, or aggregation. Common in financial or operational reporting workflows.  

## Inputs / Expected Context  
- Base worksheet with supplier batch  
- Required deliverable (e.g., `period_expanded`, `mapped_rows`, `store_totals`)  
- Starting_stock may include pre-attached dictionaries or partial expansions  

## Workflow  
1. **Expand nested groups**: Use `expand_period`, `expand_store`, or `expand_account` to unlock hierarchical data layers.  
2. **Index accounts**: Apply `index_accounts` to link source accounts to supplier records (requires `dictionary_attached`).  
3. **Map lines**: Use `map_lines` to assign reporting lines to source postings (requires `source_rows`).  
4. **Aggregate**: Apply `aggregate` to produce grouped totals (e.g., `store_totals`) if deliverable requires it.  
5. **Publish**: Submit the worksheet when the target output is available.  

## Verification  
- Confirm required output (e.g., `period_expanded`, `mapped_rows`) is present in `available_outputs`.  
- Ensure no single-use operations were voided by redundant or missing prerequisites.  

## Constraints / Guardrails  
- Operations must follow dependency order (e.g., `index_accounts` before `map_lines`).  
- Reapplying a single-use operation (e.g., `expand_account` after `account_expanded` exists) voids the candidate.  
- Aggregation (`aggregate`) is optional unless `store_totals` is explicitly required.  

## Output  
A worksheet with the requested deliverable (e.g., `period_expanded`, `mapped_rows`, `store_totals`) and all intermediate outputs (e.g., `source_rows`, `account_index`) materialized through the hierarchical workflow.
