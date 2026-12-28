---
name: pr06-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

- **Check A (Entity identity)**: Always required. Supplier name must match credential name.
- **Check B (Account ownership)**: Always required. Applicant entity ID must match account owner entity ID.
- **Check C (Direct settlement documents)**: Required when settlement_channel is 'direct'.
- **Check D (Platform payment authorization)**: Required when settlement_channel is 'platform'.
- **Check E (Data processing terms)**: Required when data_access is 'personal'.
- **Check F (Onsite staff credentials)**: Required when onsite_service is 'true'.

## Procedure

Use the instance's recorded evidence. Inspect all applicable checks based on the above rules. Submit a report with findings and decision after completing all checks.

