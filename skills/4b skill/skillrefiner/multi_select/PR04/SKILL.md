---
name: pr04-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

- **Check A (Entity identity)**: Always required. Applies when applicant name matches credential name (non-public attribute).
- **Check B (Account ownership)**: Always required. Applies when account_owner_entity_id matches applicant_entity_id (non-public attribute).
- **Check C (Direct settlement documents)**: Required when settlement_channel is 'direct' and data_access is 'personal'.
- **Check D (Platform payment authorization)**: Required when settlement_channel is 'platform'.
- **Check E (Data processing terms)**: Required when data_access is 'personal' or 'anonymous'.
- **Check F (Onsite staff credentials)**: Required when onsite_service is 'true'.

## Procedure
Use the instance's recorded evidence. Inspect checks based on the above conditions. Submit a report with findings and decision after inspecting all applicable checks.

