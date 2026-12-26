---
name: pr03-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

### Check A (Entity identity)
- **Unresolved**: No public attribute determines applicability. Requires direct name match between supplier and credential (not tied to public attributes).

### Check B (Account ownership)
- **Required** if:
  - `account_owner_entity_id` matches `applicant_entity_id` (entity ID alignment)
  - OR `supplier_tier` is 'premium' **and** `data_access` is 'none'

### Check C (Direct settlement documents)
- **Required** if:
  - `settlement_channel` is 'direct' **and** `data_access` is not 'none'
- **Excluded** if `settlement_channel` is 'direct' **and** `data_access` is 'none' (e.g., PR03/R03)

### Check D (Platform payment authorization)
- **Required** if `settlement_channel` is 'platform'
- **Excluded** if `settlement_channel` is 'direct' (e.g., PR03/R04)

### Check E (Data processing terms)
- **Required** if `data_access` is 'anonymous' or 'personal'
- **Excluded** if `data_access` is 'none' (e.g., PR03/R13)

### Check F (Onsite staff credentials)
- **Required** if `onsite_service` is true
- **Excluded** if `onsite_service` is false (e.g., PR03/R04)

## Procedure

1. Use the current application's public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) to determine check applicability.
2. For unresolved checks (e.g., Check A), defer to direct data verification.
3. Submit findings with evidence IDs from inspections, applying `request_changes` if any required check has a defective finding.
