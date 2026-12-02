---
name: pr07-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

Each check applies if its conditions are met by at most two of the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) as defined in the fact definitions. Use recorded evidence to validate check applicability against attribute conditions.

## Procedure

Read the current task, apply the policy, and use the available tools to finish. Inspect all applicable checks based on attribute dependencies (e.g., check C when settlement_channel is 'direct', check E when data_access is 'personal', check F when onsite_service is 'true', check D when settlement_channel is 'platform'). Complete all applicable checks even when defects are found. Submit the report with 'approve' when all checks are consistent, or 'request_changes' when defects are found. Use evidence IDs and findings from successful inspections to construct the report.

## Policy mappings

Check A: Always required.  
Check B: Always required.  
Check C: Required when settlement_channel is 'direct'.  
Check D: Required when settlement_channel is 'platform'.  
Check E: Required when data_access is 'personal'.  
Check F: Required when onsite_service is 'true'.  
