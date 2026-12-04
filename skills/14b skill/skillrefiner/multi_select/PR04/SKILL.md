---
name: pr04-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

Use the instance's recorded evidence and apply attribute-specific check conditions:
- Check A: Always required (entity identity verification)
- Check B: Required when supplier_tier=premium OR onsite_service=true (account ownership verification)
- Check C: Required only when settlement_channel=direct (direct settlement documents)
- Check D: Required only when settlement_channel=platform (platform payment authorization)
- Check E: Required when data_access=personal OR data_access=anonymous (data processing terms)
- Check F: Required when onsite_service=true (onsite staff credentials)

## Procedure

Read the current task, apply the policy, and use the available tools to finish.