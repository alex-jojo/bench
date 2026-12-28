---
name: group-expansion-for-publication
description: |
  High-level pattern for expanding store, account, and period groups to generate required outputs for publication
---

# Group Expansion for Publication  

## Purpose  
Provide a reusable framework for expanding store, account, and period groups to generate required outputs (store_expanded, account_expanded, period_expanded) that enable successful publication.  

## When to Use  
- Work orders requiring expansion of store, account, or period groups to materialize specific outputs  
- Tasks where publication depends on the presence of expanded group outputs  
- Scenarios involving multiple group expansions in sequence  

## Inputs / Expected Context  
- Initial worksheet with base data and starting_stock outputs  
- Required outputs (store_expanded, account_expanded, period_expanded) for publication  
- Available tools: expand_store, expand_account, expand_period, load_dictionary, map_lines, aggregate, publish  

## Workflow  
1. **Expand Groups**: Apply expand_store, expand_account, and expand_period in sequence to generate required expanded outputs.  
2. **Validate Outputs**: Ensure expanded group outputs (store_expanded, account_expanded, period_expanded) are present in available_outputs.  
3. **Publication**: Use publish to submit the worksheet for delivery once all required outputs are materialized.  

## Verification  
- Check that required expanded outputs (store_expanded, account_expanded, period_expanded) are present in available_outputs before publication.  
- Confirm that publication is accepted (task_success: true) after all required outputs are generated.  

## Constraints / Guardrails  
- Group expansions must be applied in the correct order (store → account → period) for dependent outputs.  
- Missing prerequisites (e.g., dictionary_attached) void the candidate and end the order.  
- Single-use operations (e.g., index_accounts, aggregate) cannot be reapplied after failure.  

## Output  
A publication-ready worksheet with expanded group outputs (store_expanded, account_expanded, period_expanded) and validated deliverable status.
