---
name: hierarchical-data-processing-with-group-expansion
description: |
  Foundation for hierarchical data processing through group expansion as prerequisite for downstream operations
---

# Hierarchical Data Processing with Group Expansion  

## Purpose  
Establish foundational grouped outputs (period_expanded, account_expanded, store_expanded) as prerequisites for downstream operations like indexing, mapping, and aggregation.  

## When to Use  
When a task requires expanding exposure groups to materialize structured outputs that enable subsequent processing steps.  

## Inputs / Expected Context  
- Exposed groups (period, account, store)  
- Deliverables dependent on grouped data structures  
- Initial state with unexpanded group keys  

## Workflow  
1. [reuse skill: group-expansion-preprocessing | when: exposed groups are present | provides: period_expanded, account_expanded, store_expanded]  
2. Validate expanded outputs are available in the worksheet.  
3. Use expanded outputs as prerequisites for indexing, mapping, or aggregation.  
4. Ensure operations follow dependency order (e.g., period → account → store).  

## Verification  
- Confirm expanded outputs (period_expanded, account_expanded, store_expanded) are present in available_outputs.  
- Verify downstream tools (index_accounts, map_lines, aggregate) can execute without voids.  

## Constraints / Guardrails  
- Only apply expansions to exposed groups.  
- Avoid redundant expansions if grouped outputs are already in starting_stock.  
- Follow tool-specific prerequisites (e.g., dictionary_attached for index_accounts).  

## Output  
Expanded group outputs (period_expanded, account_expanded, store_expanded) as foundational data structures for hierarchical processing.
