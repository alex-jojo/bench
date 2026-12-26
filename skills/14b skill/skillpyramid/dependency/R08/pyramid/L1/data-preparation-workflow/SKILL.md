---
name: data-preparation-workflow
description: |
  High-level framework for generating deliverable-specific outputs through structured data preparation
---

# Data Preparation Workflow for Deliverable-Specific Output Generation  

## Purpose  
Define a reusable framework for preparing data to meet specific output requirements by sequencing prerequisite operations, core processing tools, and validation steps.  

## When to Use  
When executing tasks that require transforming raw data into structured outputs like `period_expanded`, `mapped_rows`, or `store_totals` through a series of context-dependent operations.  

## Inputs / Expected Context  
- Base worksheet with `starting_stock` containing initial data and prerequisites  
- Clear definition of required deliverable (e.g., `mapped_rows`, `dictionary_attached`)  
- Available tools: `expand_period`, `expand_account`, `expand_store`, `load_dictionary`, `map_lines`, `aggregate`, `publish`  

## Workflow  
1. **Identify Required Outputs**  
   Determine the target deliverable (e.g., `store_expanded`, `mapped_rows`) and validate it against the worksheet's `available_outputs`.  

2. **Apply Prerequisite Operations**  
   Execute necessary expansions (e.g., `expand_store`, `expand_account`) and preparations (e.g., `load_dictionary`, `index_accounts`) to unlock intermediate data.  

3. **Execute Core Processing Tools**  
   Apply tools in sequence to generate the deliverable:  
   - Use `map_lines` to assign reporting lines (requires `source_rows` and `dictionary_attached`)  
   - Use `aggregate` to generate totals (requires `mapped_rows`)  

4. **Validate Deliverables via Publication**  
   Confirm the required output is present in `available_outputs` before calling `publish` to finalize the worksheet.  

## Verification  
Check that the deliverable (e.g., `mapped_rows`, `store_totals`) is explicitly listed in `available_outputs` and matches the work order's `required_output` field.  

## Constraints / Guardrails  
- Prerequisite operations (e.g., `expand_store` for `source_rows`, `load_dictionary` for `map_lines`) must be completed before downstream tools.  
- Avoid applying operations that void candidates (e.g., `map_lines` without `source_rows`, `expand_account` without exposed groups).  
- Publication must occur only when the deliverable is fully realized in `available_outputs`.  

## Output  
A worksheet meeting the specified deliverable requirements, validated through publication.
