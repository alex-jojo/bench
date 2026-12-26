---
name: data-preparation-mapping-workflow
description: |
  High-level workflow for structured data preparation and mapping involving group expansion, prerequisite checks, and sequential tool application
---

# Data Preparation and Mapping Workflow  

## Purpose  
Define the hierarchical decomposition of tasks required to unlock, prepare, and map structured data for deliverables like `mapped_rows`, `store_totals`, or `account_index`.  

## When to Use  
When processing work orders that require expanding data groups (store, account, period), attaching prerequisite dictionaries, indexing accounts, and applying mapping or aggregation tools in a structured sequence.  

## Inputs / Expected Context  
- Base worksheet with `starting_stock` containing initial data  
- Required deliverables (e.g., `mapped_rows`, `store_totals`, `account_index`)  
- Availability of prerequisite outputs (e.g., `dictionary_attached`, `source_rows`)  

## Workflow  
1. **Expand Data Groups**: Unlock nested data structures by applying `expand_store`, `expand_account`, or `expand_period` as needed for the deliverable.  
2. **Attach Prerequisites**: Ensure `dictionary_attached` is present via `load_dictionary` if required for indexing or mapping.  
3. **Index Accounts**: Use `index_accounts` to generate `account_index` if mapping or aggregation depends on account linkage.  
4. **Map or Aggregate**: Apply `map_lines` to assign reporting lines (producing `mapped_rows`) or `aggregate` to compute totals (producing `store_totals`) based on deliverable requirements.  
5. **Publish**: Submit the worksheet once the target output (e.g., `mapped_rows`, `store_totals`) is fully generated and all dependencies are satisfied.  

## Verification  
Confirm that required outputs (e.g., `mapped_rows`, `store_totals`, `account_index`) are present in `available_outputs` and that all prerequisite steps (e.g., expansions, dictionary attachment) were completed successfully.  

## Constraints / Guardrails  
- Tools must be applied in dependency-ordered sequences (e.g., `expand_period` before `map_lines`, `index_accounts` before `map_lines`).  
- Redundant or out-of-order operations (e.g., `load_dictionary` after `dictionary_attached` is present) void the candidate.  
- Publication is invalid if deliverable outputs are incomplete or prerequisites are unmet.  

## Output  
A structured worksheet with the requested deliverable (e.g., `mapped_rows`, `store_totals`, `account_index`) and all required intermediate outputs completed in compliance with tool dependencies.
