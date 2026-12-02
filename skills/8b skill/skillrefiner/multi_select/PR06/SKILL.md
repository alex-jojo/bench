name: pr06-policy
description: Complete supplier review tasks using the instance policy.

# Supplier review

## Applicability rules

Use the instance's recorded evidence.

### Explicit applicability conditions
- **Check A**: Always applicable (entity identity verification required)
- **Check B**: Applicable only when supplier_tier='standard'
- **Check C**: Applicable when settlement_channel='direct'
- **Check D**: Applicable when settlement_channel='platform'
- **Check E**: Applicable when data_access='personal'
- **Check F**: Applicable when onsite_service=true

### Guardrails
1. Verify all attribute combinations for checks with dependencies (B, D, E)
2. Do not submit until all checks with unresolved applicability conditions (D, E) are inspected or marked inapplicable
3. Always validate tier/channel relationships for checks with tier dependencies

## Procedure
Read the current task, apply the policy, and use the available tools to finish.