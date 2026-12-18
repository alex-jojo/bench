---
name: dependency-r09-r07
description: |
  Sequential Processing for Store Totals with Group Expansion
---

# Sequential Processing for Store Totals with Group Expansion

## Purpose
Perform the sequence of operations to generate store totals, including group expansion as a prerequisite.

## When to Use
When the deliverable requires `store_totals` and group expansion (e.g., `store_expanded`) is needed as a prerequisite.

## Inputs / Expected Context
The worksheet must contain the base supplier batch. If `store_expanded` is not present, it must be generated via `expand-group`.

## Workflow
1. [reuse skill: expand-group | when: store expansion required | provides: store_expanded]  
   Expand the store group to produce `store_expanded` if not already available.  
2. Apply `load_dictionary` to attach the account dictionary (required for `map_lines`).  
3. Apply `map_lines` to generate `mapped_rows` (prerequisite for `aggregate`).  
4. Apply `aggregate` to produce `store_totals` (the required output).  
5. Use `publish` to submit the completed worksheet.  

## Verification
Confirm `store_expanded` is available in `available_outputs` before `map_lines`, and `store_totals` is generated successfully.  

## Constraints / Guardrails
- `expand-group` must be used for store expansion if not already present.  
- The sequence assumes `load_dictionary` is required for `map_lines`.  
- Skipping prerequisites (e.g., omitting `expand-group`) invalidates the workflow.  

## Output
The `store_totals` deliverable, generated via the expanded group and mapped data.
