---
name: data-preparation-output-workflow
description: |
  High-level pattern for structured worksheet processing with dependency management
---

# Data Preparation and Output Generation Workflow  

## Purpose  
Define the sequential application of worksheet processing tools while respecting prerequisites, resource constraints, and output dependencies to achieve target deliverables.  

## When to Use  
When executing tasks requiring structured data transformation on worksheets, including account/period/store expansion, indexing, mapping, aggregation, and publication.  

## Inputs / Expected Context  
- Base worksheet with starting_stock containing supplier batch  
- Target deliverable (e.g., `account_expanded`, `mapped_rows`, `store_totals`)  
- Available outputs list to track prerequisites  

## Workflow  
1. **Preparation Phase**:  
   - Expand required groups (account/period/store) using `expand_*` tools to unlock source data  
   - Attach necessary dictionaries via `load_dictionary` if required for indexing/mapping  

2. **Processing Phase**:  
   - Index accounts (`index_accounts`) to link postings to supplier records  
   - Map lines (`map_lines`) to assign reporting lines to source rows  
   - Aggregate (`aggregate`) to generate totals for grouping keys  

3. **Validation Phase**:  
   - Use `inspect` to verify available outputs match deliverable requirements  
   - Ensure no redundant operations are applied (e.g., reusing existing `dictionary_attached`)  

4. **Publication**:  
   - Submit worksheet via `publish` only when target output is fully materialized  

## Verification  
- Confirm all required outputs (e.g., `mapped_rows`, `store_totals`) are present in available_outputs  
- Ensure no operations with unmet prerequisites were applied (e.g., `map_lines` without `source_rows`)  
- Validate work unit consumption aligns with expected resource limits  

## Constraints / Guardrails  
- Single-use operations: Applying a tool twice or with missing prerequisites voids the candidate  
- Irreversible steps: Expansion operations (e.g., `expand_store`) permanently modify worksheet state  
- Dependency order: Processing steps must follow prerequisite chains (e.g., `index_accounts` → `map_lines` → `aggregate`)  

## Output  
A completed worksheet meeting the requested deliverable with all intermediate outputs validated and no voided operations.
