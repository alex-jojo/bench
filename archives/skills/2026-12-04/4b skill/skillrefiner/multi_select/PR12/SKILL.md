name: pr12-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Explicit Applicability Rules
- Check A: Always required (entity identity)
- Check B: Always required (account ownership)
- Check C: Required when settlement_channel=direct and settlement_region=domestic
- Check D: Required when settlement_channel=platform
- Check E: Required when data_access=personal or anonymous
- Check F: Required when onsite_service=true

### Guardrails
- Check C applies only when settlement_channel is direct
- Check D applies only when settlement_channel is platform
- Check E applies when data_access is not 'none'
- Check F applies when onsite_service is 'true'
- Check B applies when supplier_tier is 'standard'