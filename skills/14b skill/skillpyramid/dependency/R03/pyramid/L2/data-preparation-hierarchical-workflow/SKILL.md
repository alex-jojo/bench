---
name: data-preparation-hierarchical-workflow
description: |
  Abstract workflow for structured data preparation involving group expansion, prerequisite validation, and sequential tool application for mapping and aggregation
---

# Hierarchical Data Preparation Workflow  

## Purpose  
Define the high-level structural decomposition for unlocking, preparing, and mapping structured data through sequential tool application, respecting dependency chains and resource constraints.  

## When to Use  
When processing work orders requiring hierarchical data preparation for deliverables like `mapped_rows`, `store_totals`, or `account_index`, involving group expansion (store, account, period), prerequisite checks, and sequential execution of mapping or aggregation tools.  

## Inputs / Expected Context  
- Base worksheet with `starting_stock` containing initial data  
- Required deliverables (e.g., `mapped_rows`, `store_totals`, `account_index`)  
- Availability of prerequisite outputs (e.g., `dictionary_attached`, `source_rows`)  

## Workflow  
1. **Group Expansion**: Unlock nested data structures by applying `expand_store`, `expand_account`, or `expand_period` in dependency-ordered sequences as required by the deliverable.  
2. **Prerequisite Attachment**: Ensure `dictionary_attached` is present via `load_dictionary` if required for indexing or mapping.  
3. **Indexing**: Use `index_accounts` to generate `account_index` if mapping or aggregation depends on account linkage.  
4. **Mapping/Aggregation**:  
   [reuse skill: data-preparation-mapping-workflow | when: deliverable is `mapped_rows` | provides: `mapped_rows`]  
   If deliverable is `store_totals`, apply `aggregate` to compute totals (producing `store_totals`) after ensuring `mapped_rows` are available.  
5. **Publication**: Submit the worksheet once the target output (e.g., `mapped_rows`, `store_totals`) is fully generated and all dependencies are satisfied.  

## Verification  
Confirm that required outputs (e.g., `mapped_rows`, `store_totals`, `account_index`) are present in `available_outputs` and that all prerequisite steps (e.g., expansions, dictionary attachment) were completed successfully.  

## Constraints / Guardrails  
- Tools must be applied in dependency-ordered sequences (e.g., `expand_period` before `map_lines`, `index_accounts` before `map_lines`).  
- Redundant or out-of-order operations (e.g., `load_dictionary` after `dictionary_attached` is present) void the candidate.  
- Publication is invalid if deliverable outputs are incomplete or prerequisites are unmet.  

## Output  
A structured worksheet with the requested deliverable (e.g., `mapped_rows`, `store_totals`, `account_index`) and all required intermediate outputs completed in compliance with tool dependencies.
