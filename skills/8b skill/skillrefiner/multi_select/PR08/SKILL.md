name: pr08-policy
description: Complete supplier review tasks using the instance policy.

# Supplier review

## Applicability rules

Use the instance's recorded evidence. Inspect checks only if all attribute dependencies are explicitly verified.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Explicit applicability conditions

- Check C (Direct settlement documents) applies if settlement_channel is 'direct'
- Check B (Account ownership) applies when data_access is 'none' and entity ID correlation is confirmed
- Check E (Data processing terms) applies when data_access is 'personal'
- Check D (Platform payment authorization) applies when settlement_channel is 'platform'
- Check F (Onsite staff credentials) applies when onsite_service is 'true'

### Guardrails

1. Verify all attribute combinations for checks with dependencies before concluding inapplicability
2. Never inspect checks A/B without explicit entity ID/credential matching conditions
3. Complete all applicable checks regardless of defects

### Priority order

1. Inspect checks tied to settlement_channel and data_access attributes first
2. Follow attribute-value correlations for applicability determination
3. Map checks to specific attribute pairs (max two attributes per check)