name: pr05-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

- **Check A**: Always required.
- **Check B**: Required if settlement_region is 'overseas' or supplier_tier is 'premium'.
- **Check C**: Required if settlement_channel is 'direct'.
- **Check D**: Required if settlement_channel is 'platform'.
- **Check E**: Required if data_access is 'personal'.
- **Check F**: Required if onsite_service is 'true'.

## Procedure

Read the current task, apply the policy, and use the available tools to finish. Verify all attribute conditions explicitly before inspection. Skip checks if their conditions are not met. Submit only applicable checks with verified findings.