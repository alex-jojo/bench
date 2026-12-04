---
name: pr09-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

**Check-specific attribute conditions:**
- **Check C (Direct settlement documents):** Apply only when `settlement_channel` is 'direct' **and** `settlement_region` is 'domestic'. If `settlement_region` is 'overseas', check is inapplicable regardless of channel.
- **Check D (Platform payment authorization):** Apply when `settlement_channel` is 'platform'.
- **Check E (Data processing terms):** Apply when `data_access` is 'personal'.
- **Check F (Onsite staff credentials):** Apply when `onsite_service` is 'true'.

**Guardrails:**
- Each check applies **solely based on its defined conditions** (e.g., Check A depends only on entity identity attributes, not supplier tier or onsite_service). Do not infer dependencies between checks and attributes not explicitly stated.
- Systematically evaluate all checks whose conditions are met by the application's attributes, regardless of initial data availability.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.