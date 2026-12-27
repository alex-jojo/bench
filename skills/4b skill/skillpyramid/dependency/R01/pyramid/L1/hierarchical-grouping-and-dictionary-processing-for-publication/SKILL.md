---
name: hierarchical-grouping-and-dictionary-processing-for-publication
description: |
  A high-level framework for orchestrating hierarchical data expansions, dictionary attachments, and mapping workflows to enable publication of structured financial data.
---

# Hierarchical Grouping and Dictionary Processing for Publication  

## Purpose  
Provide a reusable pattern for organizing data through hierarchical grouping (period, store, account) and dictionary processing to generate deliverable outputs for publication.  

## When to Use  
When a work order requires materializing grouped data (period_expanded, store_expanded, account_expanded), attaching a dictionary (dictionary_attached), and generating reporting lines (mapped_rows) to meet publication criteria.  

## Inputs / Expected Context  
- A worksheet containing base data (e.g., base_worksheet, source_rows).  
- Exposed groups (period, store, account) for expansion.  
- A pre-loaded account dictionary (dictionary_attached) or the ability to load it.  

## Workflow  
1. **Expand hierarchical groups**: Apply `expand_period`, `expand_store`, and `expand_account` to generate period_expanded, store_expanded, and account_expanded.  
2. **Attach dictionary**: Use `load_dictionary` to attach the account dictionary (dictionary_attached) if not pre-loaded.  
3. **Map reporting lines**: Apply `map_lines` to assign reporting lines to source accounts (requires dictionary_attached and account_expanded).  
4. **Aggregate data**: Use `aggregate` to generate store_totals if needed for deliverable validation.  
5. **Publish**: Submit the worksheet for publication once all required outputs (e.g., account_expanded, dictionary_attached, mapped_rows) are materialized.  

## Verification  
- Confirm all required outputs (e.g., period_expanded, store_expanded, account_expanded, dictionary_attached) are present in available_outputs.  
- Validate that publication is accepted (`publication_accepted`) after all prerequisites are met.  

## Constraints / Guardrails  
- Group expansions must occur in sequence (period → store → account) to ensure dependency chains.  
- `load_dictionary` is required if dictionary_attached is not pre-loaded.  
- Reusing already applied operations (e.g., `index_accounts`, `aggregate`) voids the candidate.  
- `source_rows` must be preserved or explicitly generated before mapping or aggregation.  

## Output  
A publication-ready worksheet with materialized grouped data, attached dictionary, and required outputs (e.g., account_expanded, mapped_rows, store_totals) to meet deliverable criteria.
