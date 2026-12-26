---
name: group-expansion-sequence-for-data-unlocking
description: |
  Unlock data by sequentially expanding nested groups and attaching prerequisites to enable required outputs.
---

# Group Expansion Sequence for Data Unlocking  

## Purpose  
Provide a structured workflow to unlock data outputs (`source_rows`, `mapped_rows`, `store_totals`) by expanding nested groups (store → account → period) and attaching prerequisites (dictionary, mappings) in a dependency-aware sequence.  

## When to Use  
When the deliverable requires data outputs that depend on group expansions, dictionary attachment, or mapping operations. This applies to tasks involving raw data access, reporting-line detail, or aggregated totals.  

## Inputs / Expected Context  
- A worksheet with `starting_stock` containing supplier batch data.  
- A clear deliverable target (e.g., `source_rows`, `mapped_rows`, `store_totals`).  
- No prior expansions, mappings, or dictionary attachments unless specified in `starting_stock`.  

## Workflow  
1. **Inspect** the worksheet to identify missing prerequisites (e.g., `source_rows`, `dictionary_attached`).  
2. **Expand groups** in the order: `expand_store` → `expand_account` → `expand_period`, if required to unlock nested data.  
3. **Attach prerequisites** (e.g., `load_dictionary`) before mapping or indexing operations.  
4. **Index accounts** (`index_accounts`) if needed to link source accounts to supplier records.  
5. **Map lines** (`map_lines`) to assign reporting lines to postings, if the deliverable requires `mapped_rows`.  
6. **Aggregate** (`aggregate`) to produce `store_totals` if the deliverable requires aggregated data.  
7. **Publish** only after the target output is available in `available_outputs`.  

## Verification  
- Confirm `source_rows`, `mapped_rows`, or `store_totals` appear in `available_outputs` after each critical step.  
- Ensure no irreversible voids occur by validating prerequisites before applying dependent operations (e.g., `map_lines` requires `source_rows` and `dictionary_attached`).  

## Constraints / Guardrails  
- Group expansions must follow the hierarchy: store → account → period. Deviating from this order may fail to unlock data.  
- `load_dictionary` must precede `map_lines` or `index_accounts` to ensure valid reference keys.  
- Aggregation (`aggregate`) requires `mapped_rows` as input; applying it without this prerequisite voids the candidate.  
- Avoid redundant expansions if `store_expanded`, `account_expanded`, or `period_expanded` are already present in `starting_stock`.  

## Output  
A worksheet meeting the requested deliverable (`source_rows`, `mapped_rows`, or `store_totals`), with all prerequisites fulfilled and no irreversible voids.
