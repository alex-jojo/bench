---
name: structured-hierarchical-data-processing
description: |
  Abstract workflow for unlocking and processing hierarchical worksheet data through expansion, indexing, mapping, and aggregation
---

# Structured Hierarchical Data Processing Workflow  

## Purpose  
Define a standardized sequence for unlocking and processing hierarchical worksheet data to meet deliverable requirements through expansion, indexing, mapping, and aggregation.  

## When to Use  
When processing worksheets that require hierarchical group expansion (account/period/store), indexing, mapping, or aggregation to produce deliverables like `account_expanded`, `mapped_rows`, or `store_totals`.  

## Inputs / Expected Context  
- Base worksheet with supplier batch  
- Required deliverable outputs (e.g., `account_expanded`, `mapped_rows`, `store_totals`)  
- Starting_stock containing prerequisite data (e.g., `dictionary_attached`, `source_rows`)  

## Workflow  
1. **Identify Required Outputs**: Determine which deliverables (e.g., `account_expanded`, `mapped_rows`) are needed.  
2. **Prerequisite Validation**: Ensure dependencies (e.g., `dictionary_attached`, `source_rows`) are available or apply preparatory steps (e.g., `load_dictionary`).  
3. **Group Expansion**: Apply `expand_account`, `expand_period`, or `expand_store` to unlock nested data structures.  
4. **Indexing**: Use `index_accounts` to link source accounts to supplier records if `account_index` is required.  
5. **Mapping**: Execute `map_lines` to assign reporting lines to postings, requiring `source_rows` and `account_index`.  
6. **Aggregation**: Use `aggregate` to produce totals for grouping keys (e.g., `store_totals`).  
7. **Publish**: Submit the worksheet when all required deliverables are met.  

## Verification  
- Confirm required outputs (e.g., `account_expanded`, `mapped_rows`) are present in `available_outputs`.  
- Ensure no voided candidates due to missing prerequisites or incorrect operation order.  

## Constraints / Guardrails  
- Operations are single-use; applying an operation without prerequisites voids the candidate.  
- Expansion order may affect data availability (e.g., `expand_store` may be required before `map_lines`).  
- Publication requires all deliverables to be explicitly met.  

## Output  
A worksheet with all required deliverables (e.g., `account_expanded`, `mapped_rows`, `store_totals`) successfully materialized and published.
