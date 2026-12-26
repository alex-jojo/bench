---
name: pr03-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

### Check A (Entity identity)
Always applicable. No attribute dependency. Verify applicant_name matches credential_name.

### Check B (Account ownership)
Applicable when applicant_entity_id matches account_owner_entity_id. Also applicable when supplier_tier is 'premium'.

### Check C (Direct settlement documents)
Applicable when settlement_channel is 'direct' and data_access is not 'none'.

### Check D (Platform payment authorization)
Applicable only when settlement_channel is 'platform'.

### Check E (Data processing terms)
Applicable when data_access is 'anonymous' or 'personal'.

### Check F (Onsite staff credentials)
Applicable when onsite_service is 'true'.

## Procedure

1. Inspect checks based on derived conditions.
2. Submit findings with evidence IDs for all applicable checks.
3. Use `request_changes` if any applicable finding is defective.
4. Complete all checks before submission.

