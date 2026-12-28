---
name: publication-pipeline-coordination
description: |
  High-level framework for orchestrating group expansions, data mapping, and aggregation in sequence to enable publication
---

# Publication Pipeline Coordination  

## Purpose  
Provide a reusable pattern for coordinating group expansions, data mapping, and aggregation in sequence to generate publication-ready outputs.  

## When to Use  
- Work orders requiring expansion of store, account, or period groups to materialize specific outputs  
- Tasks where publication depends on the presence of expanded group outputs  
- Scenarios involving multiple group expansions in sequence with prerequisite data loading  

## Inputs / Expected Context  
- Initial worksheet with base data and starting_stock outputs  
- Required outputs (store_expanded, account_expanded, period_expanded, dictionary_attached, mapped_rows, store_totals) for publication  
- Available tools: expand_store, expand_account, expand_period, load_dictionary, map_lines, aggregate, publish  

## Workflow  
1. **Expand Groups**: Apply store → account → period expansions in sequence to generate required expanded outputs.  
2. **Load Dictionary**: Attach the account dictionary to enable mapping and aggregation.  
3. **Map Lines**: Assign reporting lines to source accounts using the loaded dictionary.  
4. **Aggregate/Process**: Use aggregation or other tools to generate totals or mapped rows as needed.  
5. **Validate Outputs**: Ensure all required expanded outputs and processed data are present in available_outputs.  
6. **Publication**: Submit the worksheet for delivery once all required outputs are materialized.  

## Verification  
- Confirm presence of required expanded outputs (store_expanded, account_expanded, period_expanded) and processed data (mapped_rows, store_totals) before publication.  
- Validate publication status (task_success: true) after all required outputs are generated.  

## Constraints / Guardrails  
- Group expansions must follow store → account → period order for dependent outputs.  
- Missing prerequisites (e.g., dictionary_attached) void the candidate and end the order.  
- Single-use operations (e.g., index_accounts, aggregate) cannot be reapplied after failure.  

## Output  
A publication-ready worksheet with expanded group outputs and validated deliverable status.
