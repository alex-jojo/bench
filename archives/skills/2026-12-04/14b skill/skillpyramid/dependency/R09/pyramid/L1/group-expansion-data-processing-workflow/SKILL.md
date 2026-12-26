---
name: group-expansion-data-processing-workflow
description: |
  High-level pattern for structured data processing involving group expansion, dictionary attachment, mapping, and aggregation.
---

# Group Expansion and Data Processing Workflow  

## Purpose  
Define a hierarchical workflow for structured data processing that includes expanding nested groups, attaching reference data, mapping records, and aggregating results based on task-specific deliverables.  

## When to Use  
Use this pattern for tasks requiring structured data transformation where outputs like `store_expanded`, `period_expanded`, `account_expanded`, `mapped_rows`, or `store_totals` are needed.  

## Inputs / Expected Context  
- Starting stock containing supplier batch data  
- Required deliverable output (e.g., `source_rows`, `mapped_rows`, `store_totals`)  
- Worksheet state with available outputs and dependencies  

## Workflow  
1. **Expand outermost groups** (store, period) to unlock nested data structures.  
2. **Attach account dictionary** via `load_dictionary` to enable mapping operations.  
3. **Index accounts** if required to generate `account_index` for mapping.  
4. **Expand account group** to expose source rows for mapping or aggregation.  
5. **Map lines** to assign reporting lines to source records, if deliverable requires `mapped_rows`.  
6. **Aggregate** to produce totals (e.g., `store_totals`) if deliverable requires aggregation.  
7. **Publish** when all required outputs are met, ensuring no voided operations.  

## Verification  
Confirm that all prerequisites for the deliverable are met (e.g., `source_rows` for mapping, `mapped_rows` for aggregation) and that no irreversible voids occurred during processing.  

## Constraints / Guardrails  
- Operations must follow dependency order (e.g., `expand_account` before `map_lines`).  
- Aggregation (`aggregate`) requires `mapped_rows` as input.  
- Dictionary attachment (`load_dictionary`) is often prerequisite for mapping.  
- Avoid applying operations that replace required deliverables (e.g., `map_lines` for `source_rows`).  

## Output  
A structured worksheet meeting the deliverable requirements, with all intermediate outputs (e.g., `store_expanded`, `mapped_rows`) properly generated and validated.
