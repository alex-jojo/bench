---
name: pr11-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Explicit Applicability Rules
- Check A: Applies when `data_access` is 'none' or `supplier_tier` is 'standard'
- Check B: Applies when `supplier_tier` is 'standard' or 'premium'
- Check C: Applies when `settlement_region` is domestic and `settlement_channel` is direct
- Check D: Applies when `settlement_channel` is platform
- Check E: Applies when `data_access` is 'anonymous' or 'personal'
- Check F: Applies when `onsite_service` is true and `data_access` is 'none'

### Guardrail
Checks must be evaluated exclusively using the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) - no non-public factors allowed
---
