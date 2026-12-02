---
name: hierarchical-worksheet-preparation
description: |
  Abstract pattern for structured worksheet processing with tool dependencies
---

# Hierarchical Data Preparation Workflow  

## Purpose  
Define a generalized framework for unlocking worksheet outputs through sequential tool application, ensuring dependencies are resolved before irreversible operations.  

## When to Use  
When preparing worksheets with deliverables requiring hierarchical data expansion, indexing, mapping, or aggregation, where tool sequences must respect prerequisites to avoid voiding the candidate.  

## Inputs / Expected Context  
- Starting stock with base worksheet and required deliverable specification  
- Tool availability (expand, index, load, map, aggregate)  
- Explicit dependency chains between operations  

## Workflow  
1. **Unlock group expansions**: Apply `expand_account`, `expand_store`, or `expand_period` to expose nested data structures.  
2. **Establish prerequisites**: Load dictionaries (`load_dictionary`) and index accounts (`index_accounts`) to enable downstream operations.  
3. **Map and aggregate**: Use `map_lines` to assign reporting lines, followed by `aggregate` to produce totals, ensuring outputs align with deliverable requirements.  
4. **Publish**: Confirm all required outputs are present before finalizing the worksheet.  

## Verification  
- Confirm no voided operations by validating prerequisites before irreversible steps (e.g., `map_lines` requires `source_rows`, `aggregate` requires `mapped_rows`).  
- Ensure deliverable-specific outputs (e.g., `store_totals`, `dictionary_attached`) are explicitly produced.  

## Constraints / Guardrails  
- Tool order matters: Expansions must precede indexing/mapping.  
- Single-use processing: Reapplying a tool after it has been used voids the candidate.  
- Output specificity: Deliverables must match exactly (e.g., `source_rows` cannot be substituted with `mapped_rows` if explicitly required).  

## Output  
A worksheet with all required deliverable outputs unlocked through a validated sequence of tool applications, respecting hierarchical dependencies.
