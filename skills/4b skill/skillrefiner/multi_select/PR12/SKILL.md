---
name: pr12-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

### Check A (Entity identity)
Always applicable. Requires applicant_name to match credential_name.

### Check B (Account ownership)
Always applicable. Requires applicant_entity_id to match account_owner_entity_id.

### Check C (Direct settlement documents)
Applies when settlement_channel is 'direct'. Excluded when settlement_channel is 'platform'.

### Check D (Platform payment authorization)
Applies when settlement_channel is 'platform'. Excluded when settlement_channel is 'direct'.

### Check E (Data processing terms)
Applies when data_access is 'anonymous' or 'personal'. Excluded when data_access is 'none'.

### Check F (Onsite staff credentials)
Applies when onsite_service is 'true'. Excluded when onsite_service is 'false'.

## Procedure

Use the instance's recorded evidence. Inspect all applicable checks based on the public attributes. Submit a report with findings and decision after inspecting all applicable checks.

## Key observations
- Check B is always applicable (PR12/R01, PR12/R02, PR12/R06, PR12/R10, PR12/R11, PR12/R17)
- Check C applies only when settlement_channel is 'direct' (PR12/R03, PR12/R04, PR12/R12, PR12/R18)
- Check D applies only when settlement_channel is 'platform' (PR12/R01, PR12/R02, PR12/R03, PR12/R10, PR12/R20)
- Check E applies when data_access is 'anonymous' or 'personal' (PR12/R01, PR12/R03, PR12/R04, PR12/R07, PR12/R11, PR12/R13, PR12/R15)
- Check F applies only when onsite_service is 'true' (PR12/R02, PR12/R11, PR12/R15, PR12/R17)
- Check A is always applicable (PR12/R01, PR12/R02, PR12/R06, PR12/R08, PR12/R10, PR12/R13, PR12/R15)

## Notes
- Check E's applicability is not dependent on supplier_tier when data_access is 'anonymous' or 'personal' (PR12/R01, PR12/R13, PR12/R15)
- Check F's applicability is not dependent on supplier_tier (PR12/R11, PR12/R15, PR12/R17)
- Conflicting traces in PR12/R14 and PR12/R18 are resolved by prioritizing attribute-based conditions over tier-specific exceptions.