---
name: pr07-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

Use the instance's recorded evidence. Apply checks based on these explicit rules:
- **Check C** applies when `settlement_channel=direct`
- **Check E** applies when `data_access≠none`
- **Check F** applies when `onsite_service=true`
- **Checks A and B** are never applicable based on the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier). They require explicit entity identity/account ownership attributes in the application material.
- Only mark checks as applicable when attribute dependencies are confirmed through multiple distinct examples, not single observations.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.