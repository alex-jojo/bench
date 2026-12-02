name: pr04-policy
description: Complete supplier review tasks using the instance policy.

# Supplier review

## Applicability rules

Use the instance's recorded evidence. Apply checks based on these explicit conditions:

- **Check A**: Always applicable (no attribute dependencies)
- **Check B**: Applicable if entity IDs match (attribute: supplier_tier='premium')
- **Check C**: Applicable if settlement_channel='direct' and data_access!='none'
- **Check D**: Applicable if settlement_channel='platform' and data_access='personal'
- **Check E**: Applicable if data_access='personal' or 'anonymous' and supplier_tier='premium'
- **Check F**: Applicable if onsite_service=true

## Procedure

Read the current task, apply the policy, and use the available tools to finish.