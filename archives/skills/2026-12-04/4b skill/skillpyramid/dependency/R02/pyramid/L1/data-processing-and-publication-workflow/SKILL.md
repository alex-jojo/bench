---
name: data-processing-and-publication-workflow
description: |
  A high-level schema for decomposing work orders that require group expansions, tool sequences, and publication of processed data.
---

# Data Processing and Publication Workflow  

## Purpose  
Define a reusable pattern for tasks involving group expansions, tool-based data transformation, and publication of structured outputs.  

## When to Use  
For work orders requiring preprocessing of grouped data (e.g., period, store, account) through tool sequences to generate required outputs for publication.  

## Inputs / Expected Context  
- A worksheet with initial data and available outputs (e.g., `base_worksheet`, `source_rows`).  
- A deliverable that requires specific outputs (e.g., `period_expanded`, `store_expanded`, `mapped_rows`).  
- Tools for group expansions (`expand_period`, `expand_store`, `expand_account`) and data processing (`index_accounts`, `map_lines`, `aggregate`).  

## Workflow  
1. **Expand Groups**: Apply `expand_period`, `expand_store`, or `expand_account` to materialize grouping keys.  
2. **Process Data**: Use tools like `index_accounts`, `map_lines`, or `aggregate` to generate required outputs (e.g., `account_expanded`, `mapped_rows`, `store_totals`).  
3. **Validate Outputs**: Ensure all prerequisite outputs (e.g., `dictionary_attached`, `account_index`) are available.  
4. **Publish**: Submit the worksheet for publication once all required outputs are present.  

## Verification  
- Confirm the required output (e.g., `store_expanded`, `mapped_rows`) is generated.  
- Validate that publication is accepted after all dependencies are met.  

## Constraints / Guardrails  
- Tools must be applied in valid sequences (e.g., `index_accounts` before `map_lines`).  
- Missing prerequisites (e.g., `source_rows`, `dictionary_attached`) void the candidate.  
- Single-use tools cannot be reapplied once performed.  

## Output  
A published worksheet containing the required output (e.g., `period_expanded`, `store_totals`) for the deliverable.
